#!/usr/bin/env python
# coding: utf-8

# In[3]:


#Write a program for login any system password
import getpass #getpass is inbuilt library to hide password
correctpassword = "Admin123"   
attempts = 0  
maxattempts = 3
while attempts<maxattempts:
    enteredpassword = getpass.getpass("please enter password:")
    if enteredpassword == correctpassword:
        print("Password Accepted")
        break
    else:
        attempts+=1
        if attempts<maxattempts:
            print(f"wrong password! you have{maxattempts-attempts} left")
        else:
            print("Max attempt reached!please contact adminstrator")


# In[ ]:




