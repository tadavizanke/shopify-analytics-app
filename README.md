#---------Setup Instructions (ZIP Submission)-------------------------------------------------

###System Requirements:
1.Python 3.13.5
2.Postman (required for API testing)
3.Shopify Partner / Development Store (used during development)

###Steps to Run the Application:
1.Extract the ZIP file to any local folder.
2.Open a terminal and navigate to the extracted project directory.
3.Install required dependencies:  
                1.pip install flask
                2.python main.py
                3.http://127.0.0.1:5000 
                (NOTE: Opening this URL directly in a browser may show 404 Not Found.
                This is expected because the application is designed to be tested using POSTMAN.)


#--------------Architecture Explanation:-----------------------------------------------------------
The application follows a modular agent-based architecture to keep responsibilities separated and maintainable.

Key Components
1.Flask API Layer:
  Handles HTTP requests and responses
  Exposes the /ask endpoint

2.AI Analytics Agent:
  Detects user intent (sales, inventory, customers)
  Applies analytical logic
  Generates human-readable answers

3.Shopify Data Layer
  Uses Shopify store data during development
  Mock data is included in this submission to avoid exposing credentials


#----------------Agent Flow Description---------------------------------------------------

1.User submits a natural-language business question.
2.The agent identifies the intent:
  -Sales analysis
  -Inventory analysis
  -Customer behavior analysis
3.Relevant data is fetched (mocked for submission).
4.Business logic is applied (sales trends, stock prediction, repeat customers).
5.A clear, layman-friendly response is generated.
6.The final answer is returned as JSON.


#---------------------Sample API Requests & Responses(USE POSTMAN)--------------------------
using GET:

1.For Sales:
http://127.0.0.1:5000/ask?question=Sales

2.For Inventory:
http://127.0.0.1:5000/ask?question=Inventory

3.For Sales + Inventory:
http://127.0.0.1:5000/ask?question=Sales and Inventory

4.For Customer:
http://127.0.0.1:5000/ask?question=Customer

5.Last 30 days:
http://127.0.0.1:5000/ask?question=Last 30 days




