A command-line chatbot that talks to Meta's Llama 3.1 8B model via NVIDIA's
OpenAI-compatible API, holds a live conversation, and saves/reloads
conversation history across restarts.

SETUP
1. Clone the repo and install dependencies:
2. Get a free API key from https://build.nvidia.com/settings/api-keys
3. Create a .env file in the project root with key: NVIDIA_API_KEY="your key"
4. There is an empty file in the conversations folder, that is not needed. The file was added was added to ensure that the folder can be uploaded to the github.
   Also added a command line within the program as well to create the said folder if one doesn't wish to download the folder.
5. Install all the dependencies:
   **pip install -r requirements.txt**
7. To run the Program :
   **python chatbot.py**
