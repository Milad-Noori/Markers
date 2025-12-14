import pandas as pd
import numpy as np
import  cv2


img = np.zeros((600,600,3),dtype=np.uint8)
cv2.drawMarker(img , (100,100),color=(255,0,0),thickness=2,markerType=cv2.MARKER_STAR , markerSize=20)

cv2.imshow('img',img)
cv2.waitKey(0)
cv2.destroyAllWindows()