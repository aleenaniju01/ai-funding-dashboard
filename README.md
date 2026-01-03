AI Funding Dashboard

The AI Funding Dashboard is a web-based application developed to provide insights into Indian startup funding schemes through data visualization and an AI-powered multilingual assistant. The platform enables users to explore government funding initiatives, analyze application trends, and interact with an intelligent chatbot for funding-related queries.

Features

The application provides an interactive dashboard with visual analytics to represent funding application statuses such as applied, under review, approved, and rejected. It includes year-wise analysis of funding applications and integrates a multilingual AI chatbot capable of responding in major Indic languages. The platform also presents information about key government startup funding schemes with direct links to official sources and offers a clean, sidebar-based navigation with a modern user interface.

Technologies Used

Frontend
The frontend is developed using HTML, CSS, and JavaScript, with Chart.js used for rendering interactive graphs and analytics.

Backend
The backend is built using Python and FastAPI, with the OpenAI API integrated to support the AI-powered chatbot functionality.

Project Structure

ai-funding-dashboard
│
├── index.html
├── app.py
├── data
│ └── docs
│ └── grant_example.txt
├── requirements.txt
├── .gitignore
└── README.md

Environment Variables

The project uses environment variables to securely manage sensitive information such as API keys. A .env file should be created in the root directory containing the OpenAI API key. This file must be excluded from version control using .gitignore to prevent accidental exposure.

How to Run the Project

To run the backend server, install the required dependencies and start the FastAPI application using the provided commands. Once the backend is running, the frontend can be accessed by opening the index.html file in a web browser.

Use Cases

This project is suitable for academic and B.Tech mini or major projects, AI and web development practice, startup funding research, hackathons, and professional portfolio demonstrations.

Future Enhancements

The platform can be extended with real-time funding data integration, advanced analytics such as monthly and quarterly trends, user authentication, voice-enabled multilingual interactions, and cloud-based deployment for scalability.

Future Reference

This project is designed to serve as a long-term reference for future development, academic research, and professional portfolio enhancement. It can be expanded and adapted for real-world applications involving AI-driven analytics and decision support systems.

Disclaimer

This application is developed for educational and demonstration purposes only. Funding-related information is based on publicly available sources and sample datasets and should not be considered as official financial advice.

Author

Aleena Niju
B.Tech Student

Acknowledgements

Startup India Portal
Government of India public resources
Chart.js
OpenAI
