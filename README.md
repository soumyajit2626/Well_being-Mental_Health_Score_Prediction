# Wellbeing Score

**Estimate a student's mental health score from everyday habits, then watch the result come alive in an interactive 3D brain.**

## About

Wellbeing Score is a machine learning web app. You enter a student's daily habits, such as social media use, phone unlocks, study time, sleep, and physical activity, along with a few background details. A trained random forest model estimates their `Mental_Health_Score`, and a 3D particle brain on the page responds to the result.

The project shows the full path from a notebook to a deployed web app: data cleaning, modeling, a FastAPI backend, a custom 3D frontend, and a Docker deployment.

## Features

- **Live predictions:** change any control and the score updates after a short pause.
- **3D brain visualization:** a particle brain built in the browser, with warm colors that shift as the estimate changes.
- **Input checks:** the API rejects out-of-range values and unknown categories with a clear message.
- **Interactive API docs:** FastAPI generates a Swagger page at `/docs`.
- **Accessible motion:** the animation slows down when the system asks for reduced motion.
- **Ready to deploy:** includes a Dockerfile and runs on Render's free tier.


## Using the app

1. Adjust the sliders for social media time, phone unlocks, study hours, physical activity, and sleep.
2. Choose the stress level, gender, academic level, main platform, purpose of use, and country.
3. Read the score. Below about 5.8 is a lower estimate, 5.8 to 7.9 is middle, and above 7.9 is higher. Warmer colors mean a higher estimate.

The app does not save the values you enter.