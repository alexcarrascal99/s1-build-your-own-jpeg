

# formulas used: https://en.wikipedia.org/wiki/YCbCr#JPEG_conversion


class ColorTranslator:

    def rgb_to_yuv(r: int, g: int, b:int):
        y = 0.299 * r + 0.587 * g + 0.114 * b
        u = -0.168736 * r - 0.331264 * g + 0.5 * b
        v = 0.5 * r - 0.418688 * g - 0.081312 * b

        return y, u, v

    def yuv_to_rgb(y: float, u: float, v: float):
        r = y + 1.402 * v
        g = y - 0.344136 * u - 0.714136 * v
        b = y + 1.772 * u

        return r,g,b

    #test

    #1 red only -------------------------------------------------

    r = 255
    g = 0
    b = 0

    y, u, v = rgb_to_yuv(r,g,b)

    print(f"{r},{g},{b} -> {y},{u},{v}")

    #gives y = 76.24499999999999 // u = -43.02768 // v = 127.5

    r, g, b = yuv_to_rgb(y,u,v)

    print(f"{y},{u},{v} -> {r},{g},{b}")

    # gives r = 75.544 // g = 135.45884968448 // b = -226.81604896

    # --------------------------------------------------------------

    # random color

    r = 123
    g = 45
    b = 87

    y, u, v = rgb_to_yuv(r,g,b)
    
    print(f"{r},{g},{b} -> {y},{u},{v}")
    
    #gives y 
    
    r, g, b = yuv_to_rgb(y,u,v)
    
    print(f"{y},{u},{v} -> {r},{g},{b}")





# RGB → YUV → RGB. Do you get exactly the same values? If not, why not?

# No, we do not get exactly the same values. The reason is that both of the conversion formulas 
# introduce rounding errors. YUV do not represent all RGB colors as well, so it can introduce
# light discrepancies when converting two times.
