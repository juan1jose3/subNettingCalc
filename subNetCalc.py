def subnet_a(ip_add:str):
    ...
def subnet_b(ip_add:str):
    ...

def subnet_c(ip_add :str, sub_net_mask,number_sub_nets:int) -> None:
    octect_1,octect_2,octect_3,octect_4= ip_add.split(".")
    n = 1
    while (2 ** n) < number_sub_nets:
        n+=1
    
    # new mask
    new_mask = sub_net_mask + n
    last_significant_bit = 8 - (new_mask % 8)
    block_size = 2** last_significant_bit
    

    octect_1 = int(octect_1)
    octect_2 = int(octect_2)
    octect_3 = int(octect_3)
    octect_4 = int(octect_4)

    print("     Network    -->           Range       -->       Broadcast")
    for i in range(number_sub_nets):

        print(f"{i} -- {octect_1}.{octect_2}.{octect_3}.{octect_4} --> {octect_1}.{octect_2}.{octect_3}.{octect_4+1}/{octect_1}.{octect_2}.{octect_3}.{(octect_4+block_size)-2} --> {octect_1}.{octect_2}.{octect_3}.{(octect_4 +block_size)-1}")
        octect_4 += block_size
        if octect_4 == 256:
            octect_4 = 0
            octect_3 += 1
        
    


    
    
def menu():
    print("1 A class ip")
    print("2 B class ip")
    print("3 C class ip")


def main():

    while True:
        ip_address = input("Type your ip add: ")
        sub_net_mask = int(input("Subnet mask: "))
        sub_nets = int(input("Number of subnets: "))
        menu()
        option = int(input("Type option: "))
        print()

        if option == 3:
            subnet_c(ip_address,sub_net_mask,sub_nets)



if __name__ == "__main__":
    main()