import pandas as pd
import numpy as np
import cv2
import glob


images=[]
label=[]
def load_data(dataset:str):
    for item in glob.glob(dataset):
        img = cv2.imread(item)
        img =cv2.resize(img,(224,224))
        img= cv2.normalize(img,None,0,1,cv2.NORM_MINMAX,dtype=cv2.CV_64F)
        images.append(img)

        lebel = item.split("\\")[-2]
        label.append(lebel)
        return images,label



images,labels = ("kaptcha\\*\\")
print(labels)
print(images)