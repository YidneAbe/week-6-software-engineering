"""
Edge AI Prototype: Recyclable Items Classification
File: edge_ai_prototype.py
Description: Lightweight image classification model for recyclable items using TensorFlow Lite
"""

import tensorflow as tf
import numpy as np
import cv2
import os
from tensorflow import keras
from tensorflow.keras import layers
import time

class RecyclableClassifier:
    def __init__(self):
        self.model = None
        self.tflite_model = None
        self.class_names = ['plastic', 'paper', 'glass', 'metal', 'cardboard']
        
    def create_model(self):
        """Create a lightweight CNN model for edge deployment"""
        model = keras.Sequential([
            layers.Conv2D(32, (3, 3), activation='relu', input_shape=(128, 128, 3)),
            layers.MaxPooling2D(2, 2),
            layers.Conv2D(64, (3, 3), activation='relu'),
            layers.MaxPooling2D(2, 2),
            layers.Conv2D(128, (3, 3), activation='relu'),
            layers.MaxPooling2D(2, 2),
            layers.Flatten(),
            layers.Dense(512, activation='relu'),
            layers.Dropout(0.5),
            layers.Dense(5, activation='softmax')
        ])
        
        model.compile(
            optimizer='adam',
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        self.model = model
        return model
    
    def generate_synthetic_data(self, num_samples=1000):
        """Generate synthetic training data (in real scenario, use actual dataset)"""
        # This is a placeholder - in practice, use Kaggle waste classification dataset
        print("📊 Generating synthetic training data...")
        X_train = np.random.random((num_samples, 128, 128, 3)).astype(np.float32)
        y_train = keras.utils.to_categorical(
            np.random.randint(0, 5, num_samples), 
            num_classes=5
        )
        return X_train, y_train
    
    def convert_to_tflite(self):
        """Convert model to TensorFlow Lite format for edge deployment"""
        converter = tf.lite.TFLiteConverter.from_keras_model(self.model)
        converter.optimizations = [tf.lite.Optimize.DEFAULT]
        self.tflite_model = converter.convert()
        
        # Save the TFLite model
        with open('recyclable_classifier.tflite', 'wb') as f:
            f.write(self.tflite_model)
        
        print("✅ Model converted to TensorFlow Lite format")
        return self.tflite_model
    
    def test_tflite_model(self, test_data):
        """Test the TensorFlow Lite model"""
        interpreter = tf.lite.Interpreter(model_content=self.tflite_model)
        interpreter.allocate_tensors()
        
        input_details = interpreter.get_input_details()
        output_details = interpreter.get_output_details()
        
        # Test inference time
        start_time = time.time()
        
        interpreter.set_tensor(input_details[0]['index'], test_data)
        interpreter.invoke()
        
        inference_time = time.time() - start_time
        output_data = interpreter.get_tensor(output_details[0]['index'])
        
        return {
            'predictions': output_data,
            'inference_time': inference_time,
            'model_size': len(self.tflite_model) / (1024 * 1024)  # Size in MB
        }

def main():
    # Initialize classifier
    classifier = RecyclableClassifier()
    
    # Create and train model
    print("🚀 Creating Edge AI Model for Recyclable Classification")
    model = classifier.create_model()
    model.summary()
    
    # Generate synthetic data and train
    X_train, y_train = classifier.generate_synthetic_data(1000)
    X_test, y_test = classifier.generate_synthetic_data(200)
    
    print("📚 Training model...")
    history = model.fit(
        X_train, y_train,
        epochs=10,
        batch_size=32,
        validation_data=(X_test, y_test),
        verbose=1
    )
    
    # Convert to TensorFlow Lite
    tflite_model = classifier.convert_to_tflite()
    
    # Test the TFLite model
    test_sample = X_test[:1]
    results = classifier.test_tflite_model(test_sample)
    
    print(f"\n📊 Edge AI Performance Metrics:")
    print(f"Inference Time: {results['inference_time']*1000:.2f} ms")
    print(f"Model Size: {results['model_size']:.2f} MB")
    print(f"Predictions: {results['predictions']}")
    
    print("\n💡 Edge AI Benefits for Real-time Applications:")
    print("- Instant inference without internet connection")
    print("- Enhanced privacy - data never leaves the device")
    print("- Reduced latency for critical applications")
    print("- Lower bandwidth and cloud computing costs")

if __name__ == "__main__":
    main()
    