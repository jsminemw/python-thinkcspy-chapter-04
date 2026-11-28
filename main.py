from chat import chat

for temperature in range(1,6):
    print("### Temperature " + str(temperature) + ".0")
    print

    for i in range(5):
        print("Response " + str(i+1) + ": " + chat("Who are you", temperature * 1.0))                             

    print()


