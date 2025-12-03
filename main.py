import cv2
import numpy as np
import tensorflow as tf

# Load pre-trained face detection model
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Load pre-trained emotion recognition model (replace with your actual model)
# For demonstration, we'll create a dummy model
model = tf.keras.models.Sequential([
    tf.keras.layers.Dense(10, activation='relu', input_shape=(48*48,)), #Dummy Input Shape
    tf.keras.layers.Dense(3, activation='softmax') # 3 emotions: happy, sad, angry
])

model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

# Create dummy weights for the model
model.build(input_shape=(None, 48*48)) # Build the model before setting weights
dummy_weights = [np.random.rand(*w.shape) for w in model.get_weights()]
model.set_weights(dummy_weights)
# Emotion labels
emotion_labels = ['happy', 'sad', 'angry']

# Function to predict emotion from face image
def predict_emotion(face_image):
    # Resize the face image to the input size of the emotion recognition model
    resized_face = cv2.resize(face_image, (48, 48))
    # Convert to grayscale
    gray_face = cv2.cvtColor(resized_face, cv2.COLOR_BGR2GRAY)
    # Normalize pixel values to be between 0 and 1
    normalized_face = gray_face / 255.0
    # Reshape the image to match the model's input shape
    reshaped_face = normalized_face.reshape(1, 48*48)
    # Predict the emotion probabilities
    emotion_probabilities = model.predict(reshaped_face)
    # Get the index of the emotion with the highest probability
    emotion_index = np.argmax(emotion_probabilities)
    # Return the corresponding emotion label
    return emotion_labels[emotion_index]

# Open the default camera
video_capture = cv2.VideoCapture(0)

while True:
    # Read a frame from the camera
    ret, frame = video_capture.read()

    # Convert the frame to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces in the frame
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    # Iterate over the detected faces
    for (x, y, w, h) in faces:
        # Extract the face region from the frame
        face_image = frame[y:y+h, x:x+w]

        # Predict the emotion from the face image
        emotion = predict_emotion(face_image)

        # Draw a rectangle around the face and label it with the predicted emotion
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, emotion, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

        # Simulate mirror content adjustment based on emotion
        if emotion == 'happy':
            print("Displaying positive affirmations...")
        elif emotion == 'sad':
            print("Displaying calming nature scenes...")
        elif emotion == 'angry':
            print("Displaying breathing exercises...")

    # Display the resulting frame
    cv2.imshow('EmotiMirror', frame)

    # Exit the loop if the 'q' key is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the camera and close all windows
video_capture.release()
cv2.destroyAllWindows()