import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
import random
import shutil
from log_code import setup_logging
logger = setup_logging('data_splitting')
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import warnings
warnings.filterwarnings("ignore")


class FOOD_CLASSIFICATION_DATA:
    def __init__(self):
        try:
            # Original dataset path
            original_dataset = "C:\\Users\\Chandu\\OneDrive\\Desktop\\PythonProject\\Food Classification dataset"

            # Path where splited dataset will be saved
            base_output = "C:\\Users\\Chandu\\OneDrive\\Desktop\\PythonProject\\Splitted_dataset"

            # Number of images per split(class)
            train_data_count = 200
            val_data_count = 50
            test_data_count = 10

            # Creating output folders
            for split in ["training_data", "validation_data", "testing_data"]:
                for class_name in os.listdir(original_dataset):
                    os.makedirs(os.path.join(base_output, split, class_name), exist_ok=True)

            # Starts the splitting process
            for class_name in os.listdir(original_dataset):

                class_path = os.path.join(original_dataset, class_name)

                if not os.path.isdir(class_path):
                    continue

                images = os.listdir(class_path)
                random.shuffle(images)  # images will randomize

                # Select unique images from each class
                train_data_images = images[:train_data_count]
                val_data_images = images[train_data_count:train_data_count + val_data_count]
                test_data_images = images[
                    train_data_count + val_data_count:train_data_count + val_data_count + test_data_count]

                # Copy files
                for img in train_data_images:
                    shutil.copy(os.path.join(class_path, img),
                                os.path.join(base_output, "training_data", class_name, img))

                for img in val_data_images:
                    shutil.copy(os.path.join(class_path, img),
                                os.path.join(base_output, "validation_data", class_name, img))

                for img in test_data_images:
                    shutil.copy(os.path.join(class_path, img),
                                os.path.join(base_output, "testing_data", class_name, img))

            logger.info("Dataset has been splited successfully!")

        except Exception as e:
                error_type, error_msg, error_line = sys.exc_info()
                logger.info(f'Error in line no : {error_line.tb_lineno} : due to {error_msg}')


if __name__ == "__main__":
    obj = FOOD_CLASSIFICATION_DATA()


