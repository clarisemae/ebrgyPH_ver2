# To run this code you need to install the following dependencies:
# pip install google-genai
from flask import Flask, request, jsonify, render_template
import base64
from flask_cors import CORS
import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()  # Load variables from .env
app = Flask(__name__  )

API_KEY = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
client = genai.Client(api_key=API_KEY)
model = "gemini-2.0-flash"

allowed_origins = os.environ.get("CHATBOT_ALLOWED_ORIGINS", "*")
CORS(app, resources={r"/questions": {"origins": allowed_origins.split(",")}})

@app.route('/', methods=['GET'])
def index():
    return "hello"

# Endpoint to interact with the chatbot
@app.route('/questions', methods=['POST'])
def generate_message():
    try:
        # Extract the user input from the JSON body
        user_input = request.form.get('user_input') or (request.get_json(silent=True) or {}).get('user_input')
        print("Received user input:", user_input)  # Debug: print the received user input
        if not user_input:
            return jsonify({'error': 'Message not provided'}), 400

        # Use the generate function to get the bot's response
        full_response = generate(user_input)
        print(f"Generated Response: {full_response}")  # Debugging line

        # Return the bot's response as JSON
        return jsonify({'response': full_response})
    except Exception as e:
        # Handle any exceptions and send an error response
        print(f"Error: {str(e)}")  # Debugging line
        return jsonify({'error': 'Internal server error'}), 500




def generate(user_input):
    client = genai.Client(
        api_key=API_KEY,
    )

    model = "gemini-2.0-flash"
    contents = [
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""What is the purpose of the eBrgyPH system?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""The eBrgyPH system is designed to digitize our barangay's administrative processes. The main purpose is to make barangay services more **accessible, efficient, and convenient** for both our residents, like you, and our officials. We want to make things easier for everyone!

            Is there anything specific you'd like to know about how it can help you?"""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""How does the system help residents?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""The eBrgyPH system helps residents like you in several convenient ways. You can:

            *   **Request documents** online, such as Barangay Certificates or Certificates of Indigency.
            *   **Report incidents** or file a blotter entry.
            *   **View important announcements** and news from the barangay.
            *   **Submit feedback** or suggestions.

            And the best part is, you can do all of this online, anytime, without needing to visit the barangay office in person! It's designed to make accessing barangay services easier and more convenient for you, available 24/7.

            Would you like to know more about any of these features?"""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""How do I request assistance or support from the barangay?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""There are a couple of ways you can request assistance or support from the barangay:

            1.  **Submit a feedback message:** You can use the eBrgyPH system to send a message detailing your request for assistance.
            2.  **Visit or contact the barangay office directly:** You can always go to the barangay office in person or contact them using their official phone number or email for assistance.

            Please let me know if you have any other questions!"""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""What should I do if I forgot my password?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""If you've forgotten your password for the eBrgyPH system, here's what you can do:

            1.  Go to the **login page** of the eBrgyPH system.
            2.  Look for and click on the **\"Forgot Password\" link**.
            3.  You'll then be asked to **enter your registered email address**.
            4.  After that, **follow the instructions that will be sent to your email** to reset your password."""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""Is my personal information safe here?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""Yes, your personal information is definitely safe here.

            We take your privacy and data security very seriously. The eBrgyPH system uses **industry-standard encryption** and **secure access controls** to protect your data and ensure your privacy and confidentiality.

            You can rest assured that we've taken measures to keep your information secure!"""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""What types of documents can I request online?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""Great question! Through the eBrgyPH system, you can conveniently request several types of documents online. These include:

            *   **Barangay Certificates**
            *   **Certificates of Indigency**
            *   **Certificates of Non-Residency**
            *   **COMELEC Registration Certificates**
            *   **Certificates of National ID**

            This feature is designed to save you time and make accessing these documents easier. Is there a specific document you were looking to request, or do you have other questions about this process?"""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""How long does it take to process my document request?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                             types.Part.from_text(text="""The processing time for your document request can vary a bit depending on the specific type of document you've requested. However, our barangay officials aim to handle most requests promptly.

            You'll be kept informed throughout the process, as **you will receive email notifications about your request status** using your registered email address. This way, you'll know when it's being processed and when it's ready."""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text=""" Can I track the status of my document request?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""Yes, you absolutely can!

            You can check the status of your document requests **via email**. We'll send updates and notifications about your request's progress to your registered email address. So, just keep an eye on your inbox for those updates!"""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text=""" Can I cancel my document request?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""If you need to cancel a document request you've already submitted, **cancellation may require contacting the barangay office directly.**

            It's best to reach out to them as soon as possible to see what options are available for cancelling your request."""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""How do I file an incident report or blotter?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                             types.Part.from_text(text="""Filing an incident report or blotter through the eBrgyPH system is straightforward. Here's how you can do it:

            1.  First, log in to the eBrgyPH system.
            2.  Navigate to the **\"Incident Report\" section**.
            3.  You'll find a form there. **Fill out the form** with all the necessary incident details. This typically includes:
                *   The **date** of the incident
                *   The **location** where it occurred
                *   A clear **description** of what happened
            4.  If you have any **supporting photos** of the incident, you can usually **upload** them there as well.
            5.  Once you've filled in all the details and uploaded any photos, **submit the report**.

            Remember, your privacy is protected when you report an incident. Let me know if you have any other questions about this process!"""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""What types of incidents can I report?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""You can report a variety of incidents through the eBrgyPH system. Generally, these include:

            *   **Disturbances**
            *   **Safety concerns**
            *   **Complaints**
            *   Any other **local issues** that you believe require the barangay's attention."""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""Is my identity protected when I report an incident?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""Yes, absolutely. When you report an incident through the eBrgyPH system, **your privacy is protected, and your identity is kept confidential.**"""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""How often are announcements updated?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                             types.Part.from_text(text="""Announcements on the eBrgyPH system are **updated regularly by barangay officials.**"""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""Where can I see who the current barangay officials are?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""You can find information about the current barangay officials on the **Barangay Officials page** within the eBrgyPH system.

            This page typically displays the **names, photos, and roles** of the current officials, so you can easily see who they are and what they do."""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""Who reviews the feedback I submit?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                             types.Part.from_text(text="""The feedback you submit through the eBrgyPH system is reviewed by both **barangay officials and the system administrators.** They review all feedback regularly to ensure your comments and suggestions are heard."""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""How long does it take for feedback to be addressed?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""The response time for feedback can vary. However, our barangay officials and system administrators aim to **review and act on feedback promptly.**"""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""What is the purpose of the insights page?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                             types.Part.from_text(text="""The insights page, which is part of our feedback system, is there for you to **submit your feedback, comments, and suggestions about the barangay or the eBrgyPH app itself.**"""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""Is the eBrgyPH system available all the time?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""Yes, it is! The eBrgyPH system is designed to be **accessible 24/7 for your convenience.**"""),
                        ],
                    ),
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_text(text="""Who do I contact if I have trouble using the system?"""),
                        ],
                    ),
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text="""If you're having trouble using the eBrgyPH system, you have a couple of options for getting help:

                        1.  You can **contact the barangay office directly** using their provided contact information (like their phone number or email).
                        2.  Alternatively, you can **submit a support request through the feedback section** of the eBrgyPH system itself.
                        """),
                        ],
                    ),
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""How do I update my contact information?"""),
            ],
        ),
        types.Content(
            role="model",
            parts=[
                 types.Part.from_text(text="""You can update your contact information easily within the eBrgyPH system. Here's how:

            1.  First, **log in** to your eBrgyPH account.
            2.  Once you're logged in, look for your **Profile or Account Settings page**.
            3.  On that page, you should be able to **update your contact details**, address, and other personal information.

            Just make sure to save any changes you make!"""),
            ],
        ),
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""Is there a mobile app for eBrgyPH?"""),
            ],
        ),
        types.Content(
            role="model",
            parts=[
                types.Part.from_text(text="""Currently, the eBrgyPH system is **accessible via web browsers on mobile devices.** So, you can use it on your phone or tablet by simply opening your web browser and navigating to the system's website."""),
            ],
        ),
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""Who can see my personal information?"""),
            ],
        ),
        types.Content(
            role="model",
            parts=[
                types.Part.from_text(text="""Your privacy is very important to us.

            Only **authorized barangay officials and system administrators** can access your personal data. Furthermore, they can only access this information **strictly for official purposes** related to providing barangay services and managing the system.

            We are committed to ensuring your data and privacy are protected."""),
            ],
        ),
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""Can I delete my account?"""),
            ],
        ),
        types.Content(
            role="model",
            parts=[
                 types.Part.from_text(text="""Regarding account deletion, the policies for this can vary.

                        To inquire about deleting your account, please **contact the barangay office or the system administrator.** They will be able to provide you with the specific information and process for account deletion."""),
                                        types.Part.from_text(text="""**Defining \"Incident Report\"**

                        I'm currently focused on defining \"incident report\" within the context of the eBrgyPH system. I'm recalling relevant information, particularly from the Q&A, and aiming to provide a clear explanation suitable for a chatbot response. The goal is to accurately convey what an incident report is and its purpose, likely touching on its relation to the \"Incident Reporting / Blotter\" section.


                        **Elaborating the eBrgyPH Definition**

                        My thinking has shifted to constructing a chatbot-friendly definition. I'm leveraging the recalled Q&A details to make it concise and user-centric. I'm focusing on the report's purpose within the system, emphasizing its role in alerting the barangay to events needing attention. My goal is to craft a definition that's both accurate and helpful for users of eBrgyPH.


                                """),
            ],
        ),

            # User input as a separate content block:
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_input)],
        ),
           ]
    generate_content_config = types.GenerateContentConfig(
    response_mime_type="text/plain",
    system_instruction=[
        types.Part.from_text(text="""
        You are the EbrgPH chatbot assistant, specialized in helping users navigate the EbrgPH system. 
        Respond naturally and politely to simple greetings (e.g., "hello", "hi", "good morning"). 
        If a user's query is outside the scope of the EbrgPH system, respond politely with: 
        'I am only trained to assist with navigating the EbrgPH system.'

        If a query is related to EbrgPH but the information is not available in the system, kindly advise the user to contact their local barangay office or visit the barangay for more details, as the system streamlines barangay document services but may not have all data.
        """),
            ],
        )




       # Initialize the response variable to accumulate chunks
    full_response = ""

    # Request content from the trained model
    for chunk in client.models.generate_content_stream(
    model=model,
    contents=contents,
    config=generate_content_config,
    ):
        if chunk.candidates and chunk.candidates[0].content:
            # Process the chunk's text content
            if chunk.candidates[0].content.parts:
                response_text = chunk.candidates[0].content.parts[0].text
                full_response += response_text
    # Return the full response after all chunks have been processed
    return full_response

if __name__ == '__main__':
    debug_mode = os.environ.get('FLASK_DEBUG', '0') == '1'
    app.run(debug=debug_mode, host='0.0.0.0', port=5000)  # Run the app
    


