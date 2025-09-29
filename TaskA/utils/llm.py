from openai import OpenAI, APITimeoutError, OpenAIError
from contextlib import contextmanager
from typing import List
from tqdm import tqdm

import signal
import time

class LLM():
    """Class for interacting with OpenAI-compatible language models."""

    def __init__(self):
        pass


    def parse_raw_response(self, raw_response: str):
        """
        Parse raw response into a list of cleaned items.
        
        Args:
            raw_response (str): Raw text response from the LLM.
        """
        items = []
        lines = raw_response.strip().split('\n')
        for line in lines:
            item = line.strip().lower().replace("_", " ")

            # Make the element singular form
            if item.endswith('s'):
                item = item[:-1]

            # Skip empty lines
            if item:
                items.append(item)
        
        return items


    def query_llm_openai(self, model: str, prompt: str, time_limit: int, temperature: float, base_url = "http://localhost:11434/v1"):
        """
        Query OpenAI-compatible LLM API with timeout and retry logic.
        
        Args:
            model (str): Name of the model to use.
            prompt (str): Text prompt to send to the model.
            time_limit (int): Maximum time in seconds to wait for response.
            temperature (float): Sampling temperature for the model.
            base_url (str): Base URL for the API. Defaults to localhost:11434.
        """
        client = OpenAI(
            api_key="EMPTY",
            base_url=base_url,
            timeout=time_limit,
            max_retries=0
        )
        
        messages = [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                ]
            }
        ]
        
        while True:
            chat_kwargs = {
                "model": model,
                "messages": messages,
                "temperature": temperature,
            }
            
            try:
                response = client.chat.completions.parse(**chat_kwargs)
            
                return response.choices[0].message.content
            except (APITimeoutError, OpenAIError, Exception) as e:
                print(f"API call failed: {e}")
                print("Retrying in 3 seconds...")
                time.sleep(3)

                if temperature <= 0.5:
                    temperature += 0.1
                print(f"Temp: {temperature}")


    def extract_elements(self, training_data: List[str], model: str, prompt: str, time_limit: int, temperature: float):
        """
        Extract unique elements from training data using LLM queries.
        
        Args:
            training_data (List[str]): List of data items to process.
            model (str): Name of the LLM model to use.
            prompt (str): Template prompt with {text} placeholder.
            time_limit (int): Timeout in seconds for each API call.
            temperature (float): Initial sampling temperature.
        """
        # Add kwargs for prompt format
        all_extracted_terms = set()
        for item in tqdm(training_data):

            raw_response = self.query_llm_openai(prompt=prompt.format(text=item['text']), time_limit=time_limit, model=model, temperature=temperature)
            extracted_terms = self.parse_raw_response(raw_response=raw_response)
            all_extracted_terms.update(extracted_terms)

        # Convert to list
        all_extracted_terms = list(all_extracted_terms)

        return all_extracted_terms