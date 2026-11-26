#ex2: rgb to yuv and back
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

    #gives y = 76.24499999999999 // u = 84.97232 // v = 255.5

    r, g, b = yuv_to_rgb(y,u,v)

    print(f"{y},{u},{v} -> {r},{g},{b}")

    # gives r = 255.0 // g = 3.368447998752799e-05 // b = -4.8960000015085825e-05

    # --------------------------------------------------------------

    # random color

    r = 123
    g = 45
    b = 87

    y, u, v = rgb_to_yuv(r,g,b)
    
    print(f"{r},{g},{b} -> {y},{u},{v}")
    
    #gives y = 73.11 // u = 135.838592 // v = 163.58489600000001
    
    r, g, b = yuv_to_rgb(y,u,v)
    
    print(f"{y},{u},{v} -> {r},{g},{b}")

    # gives r = 123.00002419200001 // g = 45.00000301363198 // b = 86.99998502400001

    # --------------------------------------------------------------

# RGB → YUV → RGB. Do you get exactly the same values? If not, why not?

# No, we do not get exactly the same values. The reason is that both of the conversion formulas 
# introduce rounding errors. YUV do not represent all RGB colors as well, so it can introduce
# light discrepancies when converting two times.

#=================================================================================================
#=================================================================================================

#ex3 - chroma "lie"

#foto 4:1:1 size -> 1.982.988 bytes
#foto 4:2:0 size -> 1.982.396 bytes
#foto 4:2:2 size -> 2.642.436 bytes
#foto 4:4:4 size -> 3.963.654 bytes

import subprocess

def blur_chroma_and_luma(img):

    merge = "mergeplanes = format = yuv444p: map0s = 0:map0p=0: map1s=1:map1p=0: map2s=2:map2p=0" #we "route" every plane p of the result to the input

    split = "format = yuv444p, extractplanes= y + u + v [y] [u] [v];" #extract the three planes and storing them in each []

    blur_chroma = split + "[u]gblur=sigma=20[ub];[v]gblur=sigma=20[vb];[y][ub][vb]" + merge #blur u and v with sigma=20, then merge it again
    blur_luma = split + "[y]gblur=sigma=20[yb];[yb][u][v]" + merge #only blur y and merge it with the original planes

    subprocess.run(["ffmpeg", "-y", "-i", img, "-filter_complex", blur_chroma, "blur_chroma.png"]) #save both
    subprocess.run(["ffmpeg", "-y", "-i", img, "-filter_complex", blur_luma, "blur_luma.png"])

    print("done")


blur_chroma_and_luma("foto.jpeg")

# Which one do you notice?

# only the blur in the luma.

# Explain in 2-3 lines why JPEG and every video codec do this

# To compress it: with 4:2:0, the image takes half the space. We can lose data
# because the human can't see much detail in color, only in brightness 
# (as our blur changing shows), so the quality loss is almost invisible.


#=================================================================================================
#=================================================================================================

#ex: resize with ffmpeg



