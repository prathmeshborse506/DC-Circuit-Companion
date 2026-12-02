def calculate_ohms_law(voltage, current, resistance):

    voltage = str(input("Please enter the value of voltage (if unknown then enter 'NA'):   "))
    current = str(input("Please enter the value of current (if unknown then enter 'NA'):   "))
    resistance = str(input("Please enter the value of resistance (if unknown then enter 'NA'):   "))

    if (voltage == 'NA') and (current == 'NA') and (resistance == 'NA') :
        print("All values are absent.")

    elif (voltage == 'NA' and current == 'NA') or (current == 'NA' and resistance == 'NA' ) or (voltage == 'NA' and resistance == 'NA' ) :
        print("Two values are absent.")

    elif (voltage == 'NA') :
        while True:
            try:
                current = float(current)
                break
            except ValueError:
                while True:
                    try:
                        current = float(input("Invalid Input, please enter a number for the current:   "))
                        break
                    except:
                        continue
        while True:
            try:
                resistance = float(resistance)
                break
            except ValueError:
                while True:
                    try:
                        resistance = float(input("Invalid Input, please enter a number for the resistance:   "))
                        break
                    except:
                        continue
        voltage = current*resistance
        print("Voltage = ", voltage)

    elif current == 'NA' :
        while True:
            try:
                voltage = float(voltage)
                break
            except ValueError:
                while True:
                    try:
                        voltage = float(input("Invalid Input, please enter a number for the voltage:   "))
                        break
                    except:
                        continue
        while True:
            try:
                resistance = float(resistance)
                break
            except ValueError:
                while True:
                    try:
                        resistance = float(input("Invalid Input, please enter a number for the resistance:   "))
                        break
                    except:
                        continue
        print("Current = ", current)

    elif resistance == 'NA' :
        while True:
            try:
                current = float(current)
                break
            except ValueError:
                while True:
                    try:
                        current = float(input("Invalid Input, please enter a number for the current:   "))
                        break
                    except:
                        continue
        while True:
            try:
                voltage = float(voltage)
                break
            except ValueError:
                while True:
                    try:
                        voltage = float(input("Invalid Input, please enter a number for the voltage:   "))
                        break
                    except:
                        continue
        print("Resistance = ", resistance)

    else :
        print("All values are present.")

voltage = 0
current = 0
resistance = 0

print(calculate_ohms_law(voltage, current, resistance))