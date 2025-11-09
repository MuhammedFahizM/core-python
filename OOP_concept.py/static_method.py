class convertor:
    @staticmethod
    def km_to_miles(km):
        return km*0.621347
    
    @staticmethod
    def celsius_to_farenheit(celsius):
        return (celsius*9/5)+32
    
km=10
miles=convertor.km_to_miles(km)
print(f"{km} kilometers is {miles:.5f} miles")


celsius=25
faren_heit=convertor.celsius_to_farenheit(celsius)
print(f"{celsius} degree celsius is {faren_heit:.1f} degree farenheit ")
























