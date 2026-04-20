# Mandarin Traditional Chatbot

This project is a chatbot designed to assist foreigners in learning Mandarin - Traditional Chinese. The chatbot provides interactive sessions, vocabulary management, and personalized feedback to enhance the learning experience.

## Project Structure

```
mandarin-traditional-chatbot
├── src
│   └── chatbot
│       ├── __init__.py
│       ├── main.py
│       ├── core
│       │   ├── __init__.py
│       │   ├── tutor.py
│       │   └── session.py
│       ├── services
│       │   ├── __init__.py
│       │   ├── llm_client.py
│       │   └── vocabulary.py
│       └── prompts
│           └── system_prompt.txt
├── tests
│   └── test_tutor.py
├── pyproject.toml
├── requirements.txt
├── .env.example
└── README.md
```

## Installation

1. Clone the repository:

   ```
   git clone <repository-url>
   cd mandarin-traditional-chatbot
   ```

2. Create a virtual environment:

   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Usage

Run the admin dashboard UI:

```
python -m chatbot.main --mode dashboard --host 127.0.0.1 --port 5000
```

Open http://127.0.0.1:5000/admin/dashboard in your browser.

Run the CLI chatbot:

```
python -m chatbot.main --mode cli
```

Follow the on-screen instructions to interact with the chatbot and start learning Mandarin.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or features.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
