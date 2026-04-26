def recommend_resources(skill):
    resources = {
        "AWS": [
            "AWS Skill Builder",
            "AWS Cloud Practitioner YouTube Course",
            "Coursera AWS Fundamentals"
        ],
        "Machine Learning": [
            "Andrew Ng ML Course",
            "Kaggle Learn",
            "Google ML Crash Course"
        ]
    }

    return resources.get(
        skill,
        [
            "FreeCodeCamp",
            "YouTube",
            "Official Documentation"
        ]
    )
