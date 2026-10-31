# you can use python to create simple command line utilities, The argparse module 
#makes it easier to handle cammand line arguments

import argparse

parser = argparse.ArgumentParser(description="Simple Calculator")

parser.add_argument("num1", type=float, help="First number")
parser.add_argument("num2", type=float, help="Second number")
parser.add_argument("operation", choices=["add", "sub", "div", "mul"],
help="Opearation to perform")

args = parser.parse_args()

print(args)

if(args.operation == "add"):
    print(f"The result is {args.num1 + args.num2}")
elif(args.operation == "sub"):
    print(f"The result is {args.num1 - args.num2}")
elif(args.operation == "mul"):
    print(f"The result is {args.num1 * args.num2}")
elif(args.operation == "div"):
    print(f"The result is {args.num1 / args.num2}")

else:
    print("some error occurred")

