# ==========================================
# AI RESUME GAP ANALYZER
# ADVANCED SKILL RECOMMENDATION SYSTEM
# ==========================================


# ==========================================
# 1. SKILL RECOMMENDATION DATABASE
# ==========================================

SKILL_RECOMMENDATIONS = {

    "python": {
        "priority": "High",
        "recommendation": "Practice Python basics, functions, OOP, exception handling, and file handling.",
        "project": "Build a Student Management System using Python.",
        "resource": "https://docs.python.org/3/tutorial/"
    },

    "machine learning": {
        "priority": "High",
        "recommendation": "Study supervised learning, unsupervised learning, model training, and evaluation.",
        "project": "Build a Customer Churn Prediction System.",
        "resource": "https://scikit-learn.org/stable/user_guide.html"
    },

    "statistics": {
        "priority": "High",
        "recommendation": "Learn probability, distributions, hypothesis testing, and statistical analysis.",
        "project": "Perform statistical analysis on a real-world dataset.",
        "resource": "https://www.khanacademy.org/math/statistics-probability"
    },

    "tensorflow": {
        "priority": "High",
        "recommendation": "Learn TensorFlow basics and build neural network models.",
        "project": "Build an MNIST handwritten digit classifier.",
        "resource": "https://www.tensorflow.org/tutorials"
    },

    "pytorch": {
        "priority": "High",
        "recommendation": "Learn tensors, autograd, neural networks, and model training.",
        "project": "Build an image classification model.",
        "resource": "https://docs.pytorch.org/tutorials/"
    },

    "data preprocessing": {
        "priority": "High",
        "recommendation": "Practice missing value handling, encoding, normalization, and feature scaling.",
        "project": "Create a complete data preprocessing pipeline.",
        "resource": "https://scikit-learn.org/stable/modules/preprocessing.html"
    },

    "data cleaning": {
        "priority": "High",
        "recommendation": "Practice removing duplicates, handling missing values, and correcting inconsistent data.",
        "project": "Clean and prepare a messy real-world dataset.",
        "resource": "https://pandas.pydata.org/docs/"
    },

    "exploratory data analysis": {
        "priority": "High",
        "recommendation": "Learn to analyze datasets using Pandas, Matplotlib, and Seaborn.",
        "project": "Perform EDA on a sales dataset.",
        "resource": "https://www.kaggle.com/learn"
    },

    "feature engineering": {
        "priority": "High",
        "recommendation": "Practice creating useful features and selecting relevant variables.",
        "project": "Improve a machine learning model using feature engineering.",
        "resource": "https://scikit-learn.org/stable/modules/feature_selection.html"
    },

    "model evaluation": {
        "priority": "High",
        "recommendation": "Learn accuracy, precision, recall, F1-score, confusion matrix, and cross-validation.",
        "project": "Compare Logistic Regression, Decision Tree, and Random Forest.",
        "resource": "https://scikit-learn.org/stable/modules/model_evaluation.html"
    },

    "deep learning": {
        "priority": "Medium",
        "recommendation": "Study neural networks, activation functions, backpropagation, and optimization.",
        "project": "Build a neural network for image classification.",
        "resource": "https://www.deeplearning.ai/"
    },

    "classification": {
        "priority": "Medium",
        "recommendation": "Practice Logistic Regression, Decision Trees, Random Forest, and classification metrics.",
        "project": "Build a classification model using a suitable public dataset.",
        "resource": "https://scikit-learn.org/stable/supervised_learning.html"
    },

    "regression": {
        "priority": "Medium",
        "recommendation": "Practice Linear Regression, evaluation metrics, and prediction.",
        "project": "Build a house price prediction model.",
        "resource": "https://scikit-learn.org/stable/supervised_learning.html"
    },

    "docker": {
        "priority": "Medium",
        "recommendation": "Learn Docker images, containers, Dockerfiles, and application deployment.",
        "project": "Containerize a Streamlit machine learning application.",
        "resource": "https://docs.docker.com/get-started/"
    },

    "rest api": {
        "priority": "Medium",
        "recommendation": "Learn HTTP methods, API endpoints, JSON, and REST API development.",
        "project": "Create a machine learning prediction API using FastAPI.",
        "resource": "https://fastapi.tiangolo.com/tutorial/"
    },

    "rest apis": {
        "priority": "Medium",
        "recommendation": "Learn HTTP methods, API endpoints, JSON, and REST API development.",
        "project": "Create a machine learning prediction API using FastAPI.",
        "resource": "https://fastapi.tiangolo.com/tutorial/"
    },

    "cloud computing": {
        "priority": "Medium",
        "recommendation": "Understand cloud services, deployment, storage, and computing fundamentals.",
        "project": "Deploy a small machine learning application on a cloud platform.",
        "resource": "https://skillbuilder.aws/"
    },

    "aws": {
        "priority": "Medium",
        "recommendation": "Learn IAM, S3, EC2, and basic cloud deployment.",
        "project": "Deploy a Python application using AWS services.",
        "resource": "https://skillbuilder.aws/"
    },

    "cnn": {
        "priority": "Medium",
        "recommendation": "Learn convolution, filters, pooling, and image classification.",
        "project": "Build a CNN image classification model.",
        "resource": "https://www.tensorflow.org/tutorials/images"
    },

    "rnn": {
        "priority": "Medium",
        "recommendation": "Study recurrent neural networks and sequential data processing.",
        "project": "Build a simple text classification model.",
        "resource": "https://docs.pytorch.org/tutorials/"
    },

    "neural networks": {
        "priority": "Medium",
        "recommendation": "Study neurons, layers, activation functions, loss functions, and backpropagation.",
        "project": "Build a basic neural network using Python.",
        "resource": "https://www.deeplearning.ai/"
    },

    "sql": {
        "priority": "High",
        "recommendation": "Practice SELECT, JOIN, GROUP BY, subqueries, and aggregate functions.",
        "project": "Create a database and analyze sales data using SQL.",
        "resource": "https://www.w3schools.com/sql/"
    },

    "git": {
        "priority": "Low",
        "recommendation": "Learn Git commands, commits, branches, merging, and version control.",
        "project": "Manage an ML project using Git.",
        "resource": "https://git-scm.com/doc"
    },

    "github": {
        "priority": "Low",
        "recommendation": "Learn repositories, branches, pull requests, and project documentation.",
        "project": "Publish an ML project with a professional README.",
        "resource": "https://skills.github.com/"
    },

    "natural language processing": {
        "priority": "High",
        "recommendation": "Study tokenization, stemming, lemmatization, embeddings, and text classification.",
        "project": "Build a sentiment analysis application.",
        "resource": "https://www.nltk.org/"
    },

    "streamlit": {
        "priority": "Medium",
        "recommendation": "Learn Streamlit widgets, layouts, session state, and application deployment.",
        "project": "Build an interactive ML prediction dashboard.",
        "resource": "https://docs.streamlit.io/"
    }
}


# ==========================================
# 2. GENERATE RECOMMENDATIONS
# ==========================================

def recommend_skills(missing_skills):

    recommendations = []

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    for skill in missing_skills:

        skill_key = skill.lower().strip()

        details = SKILL_RECOMMENDATIONS.get(skill_key)

        if details:

            recommendation = {
                "skill": skill,
                "priority": details["priority"],
                "recommendation": details["recommendation"],
                "project": details["project"],
                "resource": details["resource"]
            }

        else:

            recommendation = {
                "skill": skill,
                "priority": "Medium",
                "recommendation": (
                    f"Study {skill}, understand its fundamentals, "
                    "and practice with hands-on exercises."
                ),
                "project": (
                    f"Build a small practical project using {skill}."
                ),
                "resource": (
                    "https://www.google.com/search?q="
                    + skill.replace(" ", "+")
                    + "+official+documentation"
                )
            }

        recommendations.append(recommendation)

    # Sort recommendations by priority

    recommendations.sort(
        key=lambda item: priority_order.get(
            item["priority"], 2
        )
    )

    return recommendations


# ==========================================
# 3. TEST RECOMMENDATION SYSTEM
# ==========================================

if __name__ == "__main__":

    sample_missing_skills = [
        "Statistics",
        "TensorFlow",
        "Docker",
        "Feature Engineering",
        "AWS",
        "SQL"
    ]

    results = recommend_skills(sample_missing_skills)

    print("\n===== SKILL LEARNING RECOMMENDATIONS =====")

    for item in results:

        print(f"\nSkill: {item['skill']}")
        print(f"Priority: {item['priority']}")
        print(f"Recommendation: {item['recommendation']}")
        print(f"Project Idea: {item['project']}")
        print(f"Learning Resource: {item['resource']}")

    print("\n==========================================")