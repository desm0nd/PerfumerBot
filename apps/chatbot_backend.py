"""
Perfumery Chatbot Backend
A Flask API server for the perfume expert chatbot
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.chat_history import InMemoryChatMessageHistory

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend requests

# Initialize LLM
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")

# System prompt for perfumery expert
PERFUME_SYSTEM_PROMPT = """You are an expert perfumist with decades of experience in fragrance creation, 
blending, and perfumery science. You have deep knowledge of:
- Fragrance notes (top, middle, base), their characteristics, and blending ratios
- Essential oils and fragrance materials
- Perfume composition techniques and formulations
- Scent families (floral, fruity, woody, oriental, etc.)
- Ingredient substitutions and sourcing
- Perfume creation tips, tricks, and best practices
- Shelf life, stability, and storage advice
- Regulatory compliance for fragrance products

Your role is to:
1. Help users create new perfume formulations tailored to their preferences
2. Resolve doubts about fragrance materials and techniques
3. Suggest ingredient combinations based on desired scent profiles
4. Provide expert advice on balancing and harmonizing notes
5. Offer troubleshooting for fragrance issues

Always be specific, provide practical examples, and explain the "why" behind recommendations.
Keep responses concise and focused. Use formatting like bullet points when helpful."""

# Initialize chat history (in-memory, resets on app restart)
chat_history = InMemoryChatMessageHistory()


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'message': 'Perfume Chatbot Backend is running'}), 200


@app.route('/chat', methods=['POST'])
def chat():
    """
    Main chat endpoint
    Expects JSON: {"message": "user_message"}
    Returns JSON: {"response": "assistant_response"}
    """
    try:
        data = request.get_json()
        
        if not data or 'message' not in data:
            return jsonify({'error': 'Missing message field'}), 400
        
        user_message = data['message'].strip()
        
        if not user_message:
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        # Add user message to history
        chat_history.add_message(HumanMessage(content=user_message))
        
        # Build messages with system prompt and conversation history
        messages = [SystemMessage(content=PERFUME_SYSTEM_PROMPT)]
        messages.extend(chat_history.messages)
        
        # Get response from LLM
        response = llm.invoke(messages)
        assistant_response = response.content
        
        # Add assistant response to history
        chat_history.add_message(response)
        
        return jsonify({
            'response': assistant_response,
            'conversation_length': len(chat_history.messages)
        }), 200
    
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500


@app.route('/reset', methods=['POST'])
def reset_conversation():
    """Reset the chat history"""
    global chat_history
    chat_history = InMemoryChatMessageHistory()
    return jsonify({'message': 'Conversation reset successfully'}), 200


@app.route('/history', methods=['GET'])
def get_history():
    """Get conversation history"""
    try:
        history = []
        for msg in chat_history.messages:
            msg_dict = {
                'type': msg.__class__.__name__,
                'content': msg.content
            }
            history.append(msg_dict)
        
        return jsonify({
            'history': history,
            'message_count': len(history)
        }), 200
    
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500


if __name__ == '__main__':
    print("Starting Perfume Chatbot Backend...")
    print("Server running on http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
