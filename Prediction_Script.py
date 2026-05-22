from tensorflow.keras.preprocessing import image
import numpy as np
img_name = list(uploaded.keys())[0]
img = image.load_img(img_name, target_size=(224, 224))
img_array = image.img_to_array(img) / 255.0
img_array = np.expand_dims(img_array, axis=0)
prediction = model.predict(img_array)
predicted_class = classes[np.argmax(prediction)]
result = f"The person is {predicted_class}"
print("Prediction:", result)