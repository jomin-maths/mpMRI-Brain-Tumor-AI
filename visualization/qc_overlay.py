import matplotlib.pyplot as plt

def overlay(image, mask, slice_idx=80):
    plt.imshow(image[:,:,slice_idx], cmap="gray")
    plt.imshow(mask[:,:,slice_idx], alpha=0.4)
    plt.axis("off")
    plt.show()

