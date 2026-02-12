def quant_bn_mc():
    mc = int(input("Digite a quantidade de maças ventidas"))
    bn = int(input("Digite a quantidade de bananas ventidas"))

    if mc == bn:
        print ("A quantidade de maças e bananas são iguais")

    elif mc > bn:
        print ("A quantidade de maças é maior que de bananas")

    else: print("A quantidade de bananas é maios que a de maças")

quant_bn_mc()