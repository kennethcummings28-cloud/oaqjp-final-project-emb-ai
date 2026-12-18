import json #Library for converting JSON text into a dictionary
import requests # Library for sending HTTP requests

def emotion_detector(text_to_analyze):
    # URL of the Watson NLP Emotion Predict function
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    # Header that selects the emotion model
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    # Input JSON with the text to analyze
    myobj = {"raw_document": {"text": text_to_analyze}}
    # Send the POST request to the API
    response = requests.post(url, json=myobj, headers=headers)
    # If the server returns 400 (blank input), return None for every key
    if response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    # Convert the response text into a dictionary
    formatted_response = json.loads(response.text)

    # Extract the set of emotions and their scores
    emotions = formatted_response['emotionPredictions'] [0] ['emotion']
    anger_score = emotions['anger']
    disgust_score = emotions['disgust']
    fear_score = emotions['fear']
    joy_score = emotions['joy']
    sadness_score = emotions['sadness']

    # Find the dominant emotion (the one with the highest score)
    dominant_emotion = max(emotions, key=emotions.get)

    # Return the required output format
    return {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score,
        'dominant_emotion': dominant_emotion
    }