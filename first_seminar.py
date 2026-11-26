#ex1: rgb to yuv and back
# formulas and numbers used: https://en.wikipedia.org/wiki/YCbCr#JPEG_conversion


class ColorTranslator:

    def rgb_to_yuv(r: int, g: int, b:int):
        y = 0.299 * r + 0.587 * g + 0.114 * b
        u = 128 - (0.168736 * r) - 0.331264 * g + 0.5 * b
        v = 128 + (0.5 * r) - 0.418688 * g - 0.081312 * b

        return y, u, v

    def yuv_to_rgb(y: float, u: float, v: float):
        r = y + 1.402 * (v - 128)
        g = y - 0.344136 * (u - 128) - 0.714136 * (v - 128)
        b = y + 1.772 * (u - 128)

        return r,g,b

    #test

    #1 red only -------------------------------------------------

    r = 255
    g = 0
    b = 0

    y, u, v = rgb_to_yuv(r,g,b)

    print(f"{r},{g},{b} -> {y},{u},{v}")

    #gives y = 76.24499999999999 // u = 171.02768 // v = 255.5

    r, g, b = yuv_to_rgb(y,u,v)

    print(f"{y},{u},{v} -> {r},{g},{b}")

    # gives r = 255.0 // g = -29.61471368448001 // b = 152.49004896

    # --------------------------------------------------------------

    # random color

    r = 123
    g = 45
    b = 87

    y, u, v = rgb_to_yuv(r,g,b)
    
    print(f"{r},{g},{b} -> {y},{u},{v}")
    
    #gives y = 73.11 // u = 177.347648 // v = 163.58489600000001
    
    r, g, b = yuv_to_rgb(y,u,v)
    
    print(f"{y},{u},{v} -> {r},{g},{b}")

    # gives r = 123.00002419200001 // g = 30.715242518015994 // b = 160.55403225599997

    # --------------------------------------------------------------

# RGB → YUV → RGB. Do you get exactly the same values? If not, why not?

# No, we do not get exactly the same values. The reason is that both of the conversion formulas 
# introduce rounding errors. YUV do not represent all RGB colors as well, so it can introduce
# light discrepancies when converting two times.

#=================================================================================================
#=================================================================================================



#ex2