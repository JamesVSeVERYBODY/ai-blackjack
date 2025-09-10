import os
from keras.models import load_model
import cv2
import numpy as np
from keras.layers import Input, Dense
from keras.layers import Conv2D, MaxPooling2D, Flatten
from keras.models import Model
from datetime import datetime
from numpy import expand_dims
from keras.utils import load_img
from keras.utils import img_to_array
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from keras.models import Sequential

def LoadCitraTraining(sDir, LabelKelas):
    JumlahKelas = len(LabelKelas)
    TargetKelas = np.eye(JumlahKelas)

    X = []
    T = []

    for i, label in enumerate(LabelKelas):
        class_images = [
            np.double(cv2.resize(cv2.imread(os.path.join(sDir, label, file), 1), (128, 128))/255).astype('float32')
            for file in os.listdir(os.path.join(sDir, label))
            if file.lower().endswith(('.jpg', '.jpeg', '.png'))
        ]
        X.extend(class_images)
        T.extend([TargetKelas[i]] * len(class_images))

    X = np.array(X)
    T = np.array(T, dtype='float32')

    return X, T

def ModelDeepLearningCNN(JumlahKelas):
    model = Sequential([
        Conv2D(32, (3, 3), activation='relu', padding='same', input_shape=(128, 128, 3)),
        MaxPooling2D((2, 2), padding='same'),
        Conv2D(32, (3, 3), activation='relu', padding='same'),
        MaxPooling2D((2, 2), padding='same'),
        Conv2D(32, (3, 3), activation='relu', padding='same'),
        Flatten(),
        Dense(100, activation='relu'),
        Dense(JumlahKelas, activation='softmax')
    ])

    model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])

    return model

def TrainingCNN(JumlahEpoh, DirektoriDataSet, LabelKelas, NamaFileBobot):
    X, D = LoadCitraTraining(DirektoriDataSet, LabelKelas)
    JumlahKelas = len(LabelKelas)

    input_img = Input(shape=(128, 128, 3))
    x = Conv2D(32, (3, 3), activation='relu', padding='same')(input_img)
    x = MaxPooling2D((2, 2), padding='same')(x)
    x = Conv2D(32, (3, 3), activation='relu', padding='same')(x)
    x = MaxPooling2D((2, 2), padding='same')(x)
    x = Conv2D(32, (3, 3), activation='relu', padding='same')(x)
    x = Flatten()(x)
    x = Dense(100, activation='relu')(x)
    x = Dense(JumlahKelas, activation='softmax')(x)
    ModelCNN = Model(input_img, x)

    ModelCNN.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])
    history = ModelCNN.fit(X, D, epochs=JumlahEpoh, shuffle=True)

    ModelCNN.save(NamaFileBobot)

    return ModelCNN, history

def Klasifikasi(DirDataSet,DirKlasifikasi,LabelKelas,ModelCNN=[]):
  X=[]
  ls = []
  DirKelas = DirDataSet+"/"+DirKlasifikasi
  print(DirKelas)
  files = os.listdir(DirKelas)
  n=0
  for f in files:
    ff=f.lower()
    print(f)
    if (ff.endswith('.jpg')|ff.endswith('.jpeg')|ff.endswith('.png')):
      ls.append(ff)
      NmFile = os.path.join(DirKelas,f)
      img= cv2.imread(NmFile,1)
      img=cv2.resize(img,(128,128))
      img= np.asarray(img)/255
      img=img.astype('float32')
      X.append(img)
    #----Akhir if-------------
  #---Akhir For
  X=np.array(X).astype('float32')

  hs = ModelCNN.predict(X)

  LKlasifikasi=[]
  LKelasCitra =[]
  
  n = X.shape[0]
  
  for i in range(n):
    v=hs[i,:]
    
    if v.max()>0.5:
      idx = np.max(np.where( v == v.max()))
      LKelasCitra.append(LabelKelas[idx])
      
    else:
        
      idx = -1
      LKelasCitra.append("-")
    #------akhir if
    LKlasifikasi.append(idx)
  #----akhir for
  LKlasifikasi = np.array(LKlasifikasi)
  return ls, hs, LKelasCitra

def LoadModel(sf):
  ModelCNN=load_model(sf)
  return ModelCNN

def Augmentasi(SPath,Kelas):
  parent_dir = SPath
  directory = Kelas
  directoryExt =directory +"_ext"
  sdirExt = os.path.join(parent_dir, directoryExt)
  if not os.path.exists(sdirExt):
    os.mkdir(sdirExt)
  directory_image =directory
  sDir = os.path.join(parent_dir, directory_image)
  files = os.listdir(sDir)
  ii=0
  for f in files:
    ff=f.lower()
    if (ff.endswith('.jpg')|ff.endswith('.jpeg')|ff.endswith('.png')):
      print(ff)
      sfs= os.path.join(sDir,ff)
      img = load_img(sfs)
      img2 = np.array(img)
      sfn= os.path.join(sdirExt, ff)
      cv2.imwrite(sfn,img2)
      data = img_to_array(img)
      samples = expand_dims(data, 0)
      datagen = ImageDataGenerator(rotation_range=90,brightness_range=[0.2,2.0],zoom_range=[0.5,2.0],width_shift_range=0.2,height_shift_range=0.2)
      it = datagen.flow(samples, batch_size=1)
      for i in range(9):
        batch = it.next()
        image = batch[0].astype('uint8')
        now = datetime.now()
        ii=ii+1
        sf = now.strftime("%Y%m%d%H%M%S")+"_"+str(ii)+".jpg"
        sfn= os.path.join(sdirExt, sf)
        cv2.imwrite(sfn,image)