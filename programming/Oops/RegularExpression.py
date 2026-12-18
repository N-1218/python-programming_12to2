# import re
# text="Python is a Programming Language...!"
# # result=re.search("Language",text)
# # print(result)
# # if result:
# #     print("match found")
# # else:
# #     print("not found")   

# # result=re.sub("Python","java",text) 
# # print(result)
# text1="python, Html, Java,C++"
# result= re.split(",",text1)
# print(result)



#special Sybmbol

# import re
# text="ritesh suresh ramesh nagesh"

# result= re.findall("....sh",text)
# print(result)
# result=re.findall("^ritesh",text)
# result=re.findall("nagesh$",text)

# print(result)

# import re
# text="ab abb abbb"
# result=re.findall("ab+",text)
# print(result)



import re
text="color colour"
result= re.findall("abcd?",text)
print(result)