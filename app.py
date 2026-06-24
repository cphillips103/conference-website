import os
from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Conference Metadata
CONF_INFO = {
    "title": "Google Cloud Tech Summit 2026",
    "date": "Wednesday, October 14, 2026",
    "location": "Google Cloud Campus, San Francisco, CA & Virtual",
    "description": "Join industry leaders, developers, and architects for a 1-day immersive conference exploring the future of cloud computing, generative AI, serverless, and real-time data analytics on Google Cloud.",
    "timezone": "PDT (UTC-7)"
}

# 1-day event: 8 talks in total + breaks
SCHEDULE = [
    {
        "type": "talk",
        "id": 1,
        "title": "Scaling Serverless Apps with Google Cloud Run",
        "time": "09:00 AM - 09:45 AM",
        "categories": ["Serverless & Containers"],
        "description": "A deep dive into the latest features of Cloud Run, including sidecars, startup CPU boost, and direct VPC egress for secure database connections.",
        "speakers": [
            {"first_name": "Sarah", "last_name": "Jenkins", "linkedin": "https://www.linkedin.com/in/sarah-jenkins-gcp"},
            {"first_name": "Michael", "last_name": "Chen", "linkedin": "https://www.linkedin.com/in/michael-chen-gcp"}
        ]
    },
    {
        "type": "talk",
        "id": 2,
        "title": "Architecting Next-Gen GenAI Applications using Vertex AI",
        "time": "09:45 AM - 10:30 AM",
        "categories": ["AI & Machine Learning"],
        "description": "Learn how to build production-grade Retrieval-Augmented Generation (RAG) applications using Vertex AI, Vector Search, and Gemini models.",
        "speakers": [
            {"first_name": "Elena", "last_name": "Rostova", "linkedin": "https://www.linkedin.com/in/elena-rostova-ai"}
        ]
    },
    {
        "type": "break",
        "id": "break-1",
        "title": "Morning Coffee & Networking",
        "time": "10:30 AM - 10:45 AM",
        "duration_minutes": 15,
        "is_lunch": False
    },
    {
        "type": "talk",
        "id": 3,
        "title": "Real-time Analytics with BigQuery and Dataflow",
        "time": "10:45 AM - 11:30 AM",
        "categories": ["Data Analytics"],
        "description": "A practical guide to ingestion and processing of streaming data feeds with Cloud Pub/Sub, transforming with Dataflow, and analyzing in BigQuery.",
        "speakers": [
            {"first_name": "David", "last_name": "Miller", "linkedin": "https://www.linkedin.com/in/david-miller-data"},
            {"first_name": "Priya", "last_name": "Patel", "linkedin": "https://www.linkedin.com/in/priya-patel-dataflow"}
        ]
    },
    {
        "type": "talk",
        "id": 4,
        "title": "Securing Cloud Workloads: Beyond the IAM Basics",
        "time": "11:30 AM - 12:15 PM",
        "categories": ["Security & Governance"],
        "description": "Explore advanced security patterns in Google Cloud, including BeyondCorp, VPC Service Controls, and automated IAM recommender pipelines.",
        "speakers": [
            {"first_name": "Alex", "last_name": "Vance", "linkedin": "https://www.linkedin.com/in/alex-vance-security"}
        ]
    },
    {
        "type": "break",
        "id": "lunch-break",
        "title": "Networking Lunch Break",
        "time": "12:15 PM - 01:15 PM",
        "duration_minutes": 60,
        "is_lunch": True
    },
    {
        "type": "talk",
        "id": 5,
        "title": "Kubernetes at Scale: Multi-Cluster Management on GKE",
        "time": "01:15 PM - 02:00 PM",
        "categories": ["Serverless & Containers"],
        "description": "Master multi-cluster deployments using GKE Enterprise, Fleet management, and Cloud Service Mesh to maintain high availability and compliance.",
        "speakers": [
            {"first_name": "Carlos", "last_name": "Mendez", "linkedin": "https://www.linkedin.com/in/carlos-mendez-gke"}
        ]
    },
    {
        "type": "talk",
        "id": 6,
        "title": "Supercharging App Development with Firebase Genkit and Gemini",
        "time": "02:00 PM - 02:45 PM",
        "categories": ["AI & Machine Learning"],
        "description": "An introduction to Firebase Genkit, showing how frontend developers can build AI-powered features quickly with TypeScript and local emulator support.",
        "speakers": [
            {"first_name": "Jessica", "last_name": "Taylor", "linkedin": "https://www.linkedin.com/in/jessica-taylor-firebase"},
            {"first_name": "Kenji", "last_name": "Takahashi", "linkedin": "https://www.linkedin.com/in/kenji-takahashi-dev"}
        ]
    },
    {
        "type": "break",
        "id": "break-2",
        "title": "Afternoon Coffee & Networking",
        "time": "02:45 PM - 03:00 PM",
        "duration_minutes": 15,
        "is_lunch": False
    },
    {
        "type": "talk",
        "id": 7,
        "title": "FinOps on Google Cloud: Optimizing Spend with BigQuery and Looker",
        "time": "03:00 PM - 03:45 PM",
        "categories": ["Data Analytics", "Security & Governance"],
        "description": "A strategic session on establishing FinOps practices, querying billing export datasets in BigQuery, and building actionable Looker dashboards.",
        "speakers": [
            {"first_name": "Marcus", "last_name": "Sterling", "linkedin": "https://www.linkedin.com/in/marcus-sterling-finops"}
        ]
    },
    {
        "type": "talk",
        "id": 8,
        "title": "Building Event-Driven Architectures with Eventarc and Workflows",
        "time": "03:45 PM - 04:30 PM",
        "categories": ["Serverless & Containers"],
        "description": "Learn how to orchestrate complex business flows across disparate services asynchronously using Eventarc events and Google Cloud Workflows.",
        "speakers": [
            {"first_name": "Amanda", "last_name": "Lewis", "linkedin": "https://www.linkedin.com/in/amanda-lewis-eventarc"}
        ]
    }
]

@app.route("/")
def home():
    # Gather all unique categories for filtering
    categories = set()
    for item in SCHEDULE:
        if item["type"] == "talk":
            for cat in item["categories"]:
                categories.add(cat)
    
    return render_template(
        "index.html", 
        info=CONF_INFO, 
        schedule=SCHEDULE, 
        categories=sorted(list(categories))
    )

@app.route("/api/schedule")
def get_schedule():
    return jsonify({
        "info": CONF_INFO,
        "schedule": SCHEDULE
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
