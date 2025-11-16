# Smart Doc Q&A

A powerful document analysis chatbot powered by Google's Gemini API. Upload your documents and ask questions about their content with AI-powered responses that include source citations.

## Features

- **Multi-Format Document Support**: Upload PDF, DOCX, TXT, and JSON files
- **AI-Powered Answers**: Get accurate answers using Google Gemini 2.5 Flash
- **Source Citations**: Every answer includes references to the source documents used
- **Session Persistence**: Chat history and uploaded documents persist during your session
- **Fast Processing**: Efficient file upload and real-time response generation
- **Secure**: API key stored as environment variable for security
- **Duplicate Prevention**: Automatic detection prevents unnecessary file re-uploads

## Quick Start

### Prerequisites

- Docker and Docker Compose (or Python 3.10+)
- Google API Key with Gemini API access

### Installation

#### Option 1: Using Docker (Recommended)

1. Clone the repository:

```bash
git clone https://github.com/Jagoum/GoogleFileSearchEngine.git
cd GoogleFileSearchEngine
```

2. Create a `.env` file in the project root:

```bash
echo "GOOGLE_API_KEY=your_api_key_here" > .env
```

3. Build and run with Docker:

```bash
docker build -t doc-chat-app .
docker run -p 8501:8501 --env-file .env doc-chat-app
```

4. Open your browser and navigate to `http://localhost:8501`

#### Option 2: Local Installation

1. Clone the repository:

```bash
git clone https://github.com/Jagoum/GoogleFileSearchEngine.git
cd GoogleFileSearchEngine
```

2. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Set your API key:

```bash
export GOOGLE_API_KEY="your_api_key_here"  # On Windows: set GOOGLE_API_KEY=your_api_key_here
```

5. Run the app:

```bash
streamlit run app.py
```

## Usage

1. **Upload Documents**: Click the file uploader in the sidebar and select a document (PDF, DOCX, TXT, or JSON)
2. **Wait for Processing**: The app will upload and process your document
3. **Ask Questions**: Type your question in the chat input field at the bottom
4. **Get Answers**: Receive AI-generated answers with source citations
5. **Upload More**: Upload additional documents to ask questions across multiple files

### Example Questions

- "Summarize the main points from this document"
- "What are the key findings mentioned in the file?"
- "Extract all email addresses from this document"
- "Explain the methodology used in this research paper"

## Project Structure

```
GoogleFileSearchEngine/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
├── .env                  # Environment variables (create this)
├── .gitignore           # Git ignore rules
├── LICENSE              # MIT License
└── README.md            # This file
```

## Technical Stack

- **Frontend**: [Streamlit](https://streamlit.io/) - Python web framework
- **AI Model**: [Google Gemini 2.5 Flash](https://ai.google.dev/) - Latest LLM
- **SDK**: [google-genai](https://github.com/googleapis/python-genai) - Official Google Gen AI Python SDK
- **Containerization**: Docker

## Requirements

- Python 3.10+
- Streamlit
- google-genai
- Valid Google API Key with Gemini API access

See `requirements.txt` for complete dependencies.

## Environment Setup

### Getting Your Google API Key

1. Go to [Google AI Studio](https://aistudio.google.com/)
2. Click "Get API Key"
3. Create a new project or select an existing one
4. Copy your API key
5. Set it as an environment variable:

   ```bash
   export GOOGLE_API_KEY="your_key_here"
   ```

## Docker Deployment

### Build the image

```bash
docker build -t doc-chat-app .
```

### Run the container

```bash
docker run -p 8501:8501 --env-file .env doc-chat-app
```

## How It Works

1. **File Upload**: Documents are uploaded to Google's file storage
2. **Processing**: Google Gemini API processes the document content
3. **Question Answering**: Your questions are sent along with the document for context
4. **Citation Generation**: The response includes references to the source documents
5. **Session Management**: All uploaded files and chat history persist in the Streamlit session

## Duplicate Upload Prevention

The app automatically detects if you've already uploaded a file by calculating an MD5 hash. This prevents unnecessary duplicate uploads and saves processing time.

## Performance Tips

- Keep documents under 50MB for optimal performance
- Start with a single document before uploading multiple files
- Clear your browser cache if you experience issues
- Increase Docker memory allocation if processing large files: `docker run -m 2g ...`

## Troubleshooting

### "GOOGLE_API_KEY environment variable not set"

- Make sure your `.env` file is created and contains your API key
- Run: `export GOOGLE_API_KEY="your_key_here"`

### "File upload failed"

- Check your API quota at [Google AI Studio](https://aistudio.google.com/)
- Ensure the file is not corrupted
- Try with a smaller file first

### "Docker build fails with timeout"

- Add timeout to pip install: Already included in Dockerfile
- Ensure stable internet connection
- Try building without cache: `docker build --no-cache -t doc-chat-app .`

### "Streamlit app not loading"

- Check if port 8501 is already in use
- Try a different port: `docker run -p 8502:8501 ...`
- Restart Docker daemon

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Google Gemini API](https://ai.google.dev/) - Powerful AI model
- [Streamlit](https://streamlit.io/) - Python web framework
- [Google Gen AI Python SDK](https://github.com/googleapis/python-genai) - Official SDK

## Support

For issues and questions:

- Open an issue on [GitHub](https://github.com/Jagoum/GoogleFileSearchEngine/issues)
- Check existing documentation

## Roadmap

- Support for more document formats (XLSX, PPT, EPUB)
- Batch document processing
- Custom system prompts
- Document summarization feature
- Export chat history
- Multi-language support
- User authentication
- Cloud storage integration (Google Drive, S3)

## API Quotas & Limits

- Free tier: 60 requests per minute
- File size limit: Per Google's documentation
- Maximum concurrent uploads: 5

For detailed quotas, visit [Google AI Studio Dashboard](https://aistudio.google.com/app/apikey).

---

Created by [Jagoum](https://github.com/Jagoum)
