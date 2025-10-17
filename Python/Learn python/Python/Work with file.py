
# fo = open('text.txt','w')
# fo.write('hi')
# fo.close()


#_____________________________

# fo = open('text.txt','a')
#
# fo.write('[[]]\n')
# fo.write('ab')
# fo.close()

#------------------------------

# fo = open('text.txt','r')
# print(fo.read(1))
# print(fo.read())
# fo.close()
# -------------------------
# fo = open('text.txt','r')
# print(fo.readline())
# print(fo.readline())
# fo.close()

# با ()fo.seek از کلمه که می بخونه را مشخص کن
# -------------------------------
# fo = open('text.txt','r')
# print(fo.readlines())
# fo.close()
#---------------------------
# import os
# os.rename('file','file.txt')

# remove
#---------------------------------
import os
if not os.path.exists('File'):
    os.mkdir('File')

fo = open('File/file.txt','w')
fo.write('hjjj')
fo.close()

