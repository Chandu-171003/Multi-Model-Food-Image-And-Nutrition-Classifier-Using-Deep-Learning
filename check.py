import sys
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import os
from log_code import setup_logging
logger = setup_logging('check')

def check_data():
    try:
        # Paths
        training_data_path = "C:\\Users\\Chandu\\OneDrive\\Desktop\\PythonProject\\Splitted_dataset\\training_data"
        validation_data_path = "C:\\Users\\Chandu\\OneDrive\\Desktop\\PythonProject\\Splitted_dataset\\validation_data"
        testing_data_path = "C:\\Users\\Chandu\\OneDrive\\Desktop\\PythonProject\\Splitted_dataset\\testing_data"

        # Image preprocessing rules
        train_data_rules = ImageDataGenerator(rescale=1. / 255, rotation_range=0.9, shear_range=0.2, zoom_range=0.5)
        val_data_rules = ImageDataGenerator(rescale=1. / 255)
        test_data_rules = ImageDataGenerator(rescale=1. / 255)

        labels = os.listdir(training_data_path)

        final_train_data = train_data_rules.flow_from_directory(
            training_data_path,
            classes=labels,
            color_mode='rgb',
            target_size=(256, 256),
            class_mode='categorical',
            batch_size=50
        )
        final_val_data = val_data_rules.flow_from_directory(
            validation_data_path,
            classes=labels,
            color_mode='rgb',
            target_size=(256, 256),
            class_mode='categorical',
            batch_size=50
        )
        final_test_data = test_data_rules.flow_from_directory(
            testing_data_path,
            classes=labels,
            color_mode='rgb',
            target_size=(256, 256),
            class_mode='categorical',
            batch_size=50,
            shuffle=False
        )

        logger.info("Data loaded successfully!")
        logger.info(f'Labels : {labels}')
        logger.info(f"Train Data: {final_train_data.samples} images belonging to {final_train_data.num_classes} classes")
        logger.info(f"Validation Data: {final_val_data.samples} images belonging to {final_val_data.num_classes} classes")
        logger.info(f"Test Data: {final_test_data.samples} images belonging to {final_test_data.num_classes} classes")


    except Exception as e:
        error_type, error_msg, error_line = sys.exc_info()
        logger.info(f'Error in line no : {error_line.tb_lineno} : due to {error_msg}')

if __name__ == "__main__":
    obj = check_data()