from fastapi import FastAPI

app = FastAPI()

@app.get("/recommend")
def recommend_items(age: int, interests: str):
    # Sample logic for recommending items based on age and interests
    recommendations = []
    
    if age < 18:
        recommendations.append("Video Games")
        recommendations.append("Toys")
    elif 18 <= age < 30:
        recommendations.append("Books")
        recommendations.append("Music Albums")
    else:
        recommendations.append("Travel Packages")
        recommendations.append("Cooking Classes")

    if "sports" in interests.lower():
        recommendations.append("Sports Equipment")
    if "technology" in interests.lower():
        recommendations.append("Gadgets")

    return {"age": age, "interests": interests, "recommendations": recommendations}