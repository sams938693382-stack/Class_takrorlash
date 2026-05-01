class Future:
    """Kelajak uchun"""
    def __init__(self,Ism,Familya,o_ism, yosh, manzil, kelajakdagi_soha, transport, karyera):
        self.name = Ism
        self.surname = Familya
        self.otasini_ismi = o_ism
        self.yosh = yosh
        self.location = manzil
        self.future_job = kelajakdagi_soha
        self.car = transport
        self.money = karyera
       
    def get_name(self):
        return f"Assalomu alaykum kelajagi buyuk {self.name} ishlaringizga omad"
    def get_surname(self):
        return f"{self.surname} zo'r familiya"
    def get_tyil(self):
        return f"{self.name}ning tugulgan yili {2026-self.yosh}"
    def get_FIO(self):
        return f"{self.surname} {self.name} {self.otasini_ismi} bu inson juda ajoyib"

# talaba = Future('Asadbek','Roziboyev',27,'X tumani Olaja qishlogi','Remoute IT job','Depal SL07','IT sohasi boyicha, Talim')
# talaba1 = Future('Husniya','Umrbekova',15,'Xonqa tuman katta kuch mallasi', 'Dasturchi','BMW', 'IT sohasi boyicha')



talaba2=Future("Mehribon","Otaboyeva","Rasulbekovna",15,"Xonqa tumani katta kuch mahallasi","dasturchi","malibu","IT sohasi boyicha")
print(talaba2.get_FIO())