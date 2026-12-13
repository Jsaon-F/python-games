def factnumber(a):
    if a != 0 and a >0 :    
        s = 1
        for i  in range(1,a+1):
            s = s*i
        return s
    elif a < 0:
        print("None")
    elif a == 0 :
        s = 0
        return s
######这是第一个，阶乘函数
def c_to_f(c):
    val = (c*9/5) + 32
    return val
def f_to_c(f):
    val = (f-32)*5/9
    return val
#这是第二个，温标转换

    