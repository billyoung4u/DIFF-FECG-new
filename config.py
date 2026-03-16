import os
from yacs.config import CfgNode as CN
import numpy as np

config = CN()
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
config.ADFECGDB = os.path.join(BASE_DIR, 'data', 'adfecgdb')
config.RESULT = os.path.join(BASE_DIR, 'resource')

###数据库###


###实验用的数据库
config.db = 'addb'

config.fecg_label = True
config.mecg_label = False


##preprocess
config.aecg_channel = [0]  ##使用的通道，总共0,1,2,3。[0,1,2,3]表示使用4个通道
config.smooth = False ##数据是否平滑，没啥用，可以忽略
config.seg_len = 992 ##输入模型的长度
config.fs = 200 ###输入数据的采样频率，这个不是数据库的原始采样频率，设定好后，数据会重采样成这个频率
config.smooth_label = False ###设为false，暂时不用
config.filter = [7.5, 75]#[3,90]#7.5,75

##model
config.train = True 
config.model_name = 'fecg' ##暂时只是保存模型数据的文件夹名
config.batch_size = 32 
config.max_epoch = 80 ###训练次数
config.loss_name = 'diff'
config.ckpt = 'ckpt' 
config.lr =0.0001#0.0001
config.lr_policy = 'plateau' ###这个还没用上
config.train_all_channel = True 

config.loss_weight = 0.5
config.sample_k = 1

##evaluate
config.seed = 1
config.qrs_thr = 50 
config.ignore_sec = 0
config.test_idx = 0



##code test
config.show_pic = False
config.show_bar = False
 

def cfg():
    return config