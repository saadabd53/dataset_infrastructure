import os

dataset_path = dataset_path = r"C:\Users\M A D I N A\OneDrive\Desktop\activiy 2\archive\seg_train\seg_train"

classes = os.listdir(dataset_path)
for class_name in classes:
    class_folder = os.path.join(dataset_path, class_name)
    count = len(os.listdir(class_folder))
    print(f'{class_name}: {count} images')
import matplotlib.pyplot as plt

class_names = []
image_counts = []

for class_name in classes:
    class_folder = os.path.join(dataset_path, class_name)
    class_names.append(class_name)
    image_counts.append(len(os.listdir(class_folder)))

plt.figure(figsize=(10, 5))
plt.bar(class_names, image_counts, color='steelblue')
plt.title('Number of Images Per Class')
plt.xlabel('Class')
plt.ylabel('Number of Images')
plt.tight_layout()
plt.show()
import matplotlib.image as mpimg

fig, axes = plt.subplots(1, len(classes), figsize=(15, 3))

for ax, class_name in zip(axes, classes):
    class_folder = os.path.join(dataset_path, class_name)
    sample_image = os.path.join(class_folder, os.listdir(class_folder)[0])
    img = mpimg.imread(sample_image)
    ax.imshow(img)
    ax.set_title(class_name)
    ax.axis('off')

plt.suptitle('Sample Images from Each Class')
plt.tight_layout()
plt.show()