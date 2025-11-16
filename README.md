This project is based on model developed by Xintao Wang
## ESRGAN (Enhanced SRGAN) [:rocket: [BasicSR](https://github.com/xinntao/BasicSR)] [[Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN)]
all credits for  model developemnet to him

 we have changeds minor layers in the netowrk to make it compute efficiently.

 > 1. Download the model and codes from [GoogleDrive](https://drive.google.com/file/d/1l0gBRMqhVLpL_-7R7aN-q-3hnv5ADFSM/view?usp=sharing)
> 2. Put LR input images in the `LR` folder
> 3. Run `python test.py`
> 4. Run `main_reverse_filter.m` in MATLAB as a post processing
> 5. The results on my computer are: Perceptual index: **1.9777** and RMSE: **15.304**
> 6. Run app.py to interface streamlit app
