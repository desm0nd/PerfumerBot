# Perfume Expert Chatbot

A web-based chatbot application that provides expert advice on fragrance creation, perfume formulation, and perfumery techniques using Google's Gemini AI.

## Project Structure

```
.
├── apps/
│   ├── chatbot_backend.py      # Flask backend API server
│   └── index.html               # Web frontend (HTML/CSS/JavaScript)
├── requirements.txt             # Python dependencies
└── .env                         # Environment variables (API key)
```

## Features

- **Expert Perfumery Knowledge**: Get detailed advice on fragrance composition, ingredient selection, and blending techniques
- **Conversation Memory**: Maintains context across multiple messages in a single session
- **Real-time Chat**: Responsive web interface with real-time message updates
- **Session Management**: Reset conversations to start fresh
- **API Endpoints**: RESTful API for extensibility

## Requirements

- Python 3.8+
- Google Gemini API key
- Modern web browser

## Installation & Setup

### 1. Install Dependencies

```bash
# Activate your virtual environment (if using one)
# On Windows:
env\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### 2. Set Up Environment Variables

Create a `.env` file in the project root with your Google API key:

```
GOOGLE_API_KEY=your_api_key_here
```

Get your API key from: https://ai.google.dev

## Running the Application

### 1. Start the Backend Server

```bash
# Navigate to the project directory
cd d:\Python\Langchain

# Activate environment
env\Scripts\activate

# Run the Flask backend
python apps/chatbot_backend.py
```

You should see:
```
Starting Perfume Chatbot Backend...
Server running on http://localhost:5000
```

### 2. Open the Frontend

Open [index.html](apps/index.html) in your web browser:
- Right-click on `apps/index.html` and select "Open with" > your browser
- Or navigate to the file in your file explorer and double-click it

## API Endpoints

### POST `/chat`
Send a message to the chatbot

**Request:**
```json
{
    "message": "How do I create a floral perfume?"
}
```

**Response:**
```json
{
    "response": "To create a floral perfume...",
    "conversation_length": 2
}
```

### GET `/health`
Check if the backend is running

**Response:**
```json
{
    "status": "ok",
    "message": "Perfume Chatbot Backend is running"
}
```

### POST `/reset`
Reset the conversation history

**Response:**
```json
{
    "message": "Conversation reset successfully"
}
```

### GET `/history`
Get the full conversation history

**Response:**
```json
{
    "history": [
        {
            "type": "HumanMessage",
            "content": "What are fragrance notes?"
        },
        {
            "type": "AIMessage",
            "content": "Fragrance notes are..."
        }
    ],
    "message_count": 2
}
```

## Usage Examples

### Example 1: Learn About Fragrance Notes
```
User: What are fragrance notes and how do they work?
Expert: Fragrance notes are categories of scents...
```

### Example 2: Get a Custom Formula
```
User: I want to create a fresh citrus perfume. Can you suggest ingredients?
Expert: I recommend using bergamot for top notes...
```

### Example 3: Troubleshooting
```
User: My perfume turned cloudy after blending. What went wrong?
Expert: Cloudiness often indicates...
```

## Customization

### Change the AI Model
Edit [chatbot_backend.py](apps/chatbot_backend.py) line 22:
```python
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")  # Change model here
```

### Customize the System Prompt
Edit the `PERFUME_SYSTEM_PROMPT` in [chatbot_backend.py](apps/chatbot_backend.py) to change the expert's personality and knowledge base.

### Modify the Frontend Styling
Edit the `<style>` section in [index.html](apps/index.html) to customize colors, fonts, and layout.

## Troubleshooting

### "Cannot connect to backend server" error
- Make sure the Flask app is running on `http://localhost:5000`
- Check that the Flask server hasn't crashed in the terminal
- Try restarting the Flask server

### API key errors
- Verify your `GOOGLE_API_KEY` is correctly set in `.env`
- Ensure the API key has access to Gemini models
- Check that the key hasn't expired

### Messages not appearing
- Open browser DevTools (F12) and check the Console tab for errors
- Check the Flask server logs for any error messages
- Ensure CORS is properly enabled (flask-cors should handle this)

## Architecture

### Backend (Flask)
- Receives chat messages via POST requests
- Maintains conversation history in memory
- Communicates with Google Gemini API
- Returns formatted responses

### Frontend (HTML/CSS/JavaScript)
- Provides user interface for chat
- Handles message input and display
- Manages conversation history visualization
- Makes API calls to the backend

## Limitations

- **Session-based**: Conversation history is lost when the server restarts
- **Single user**: Currently designed for one user at a time
- **No persistence**: Messages are not saved to a database
- **API costs**: Uses Google Gemini API which may have associated costs

## Future Enhancements

- [ ] Database persistence for conversation history
- [ ] User authentication and multi-user support
- [ ] Advanced conversation management
- [ ] Export chat history as PDF
- [ ] Mobile app version
- [ ] Integration with other AI models
- [ ] Voice input/output support

## License

This project is provided as-is for educational and personal use.

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the Flask server logs
3. Check browser console (F12) for JavaScript errors
4. Ensure all dependencies are properly installed
