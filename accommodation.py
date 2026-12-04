class Member:
    def __init__(self,name,id_number):
        self.name = name
        self.id_number = id_number

class Acommodation:
    def __init__(self,room,already_occupying,capacity):
        self.room= room
        self.already_occupying = already_occupying
        self.capacity = capacity
        self.charges = 1000
        self.occupants = []
        

    def register_room(self,member):
        if self.already_occupying < self.capacity:
            self.already_occupying += 1
            self.occupants.append({"name" : member.name ,
                                   "id_number" : member.id_number,
                                   "room" :self.room,
                                   "already_occupying" : self.already_occupying})
        else:
            print("the room has no further capacity to allow accomodation")
            

    def make_payment(self, member, amount):
      found = False

      for item in self.occupants:
        if item['name'] == member.name:
            found = True

            if amount == self.charges:
                print("Your payment is successful")

            elif amount < self.charges:
                print("Insufficient payment. You still have a balance to pay.")

            break

      if not found:
        print("Find a room first")

    def request_maintenance(self,member,maintenace_type):
        found = False
        for item in self.occupants:
            if (item['name'] == member.name
                and item['room'] == self.room):  
                print(f"we will look at the {maintenace_type} thankyou!")
                found = True
                break
        if not found:
            print("you are only allowed to request maintenance if you are registered")

member1  = Member("Kaka","43567")
member2 = Member("Come","12309")
member3 = Member("Jeff","56789")
member4 = Member("Ken","09890")
accomodation1 = Acommodation("101",0,2)
accomodation2 = Acommodation("102",0,3)
accomodation3 = Acommodation("103",0,1)
accomodation4 = Acommodation("104",0,2)
accomodation1.register_room(member1)
accomodation2.register_room(member2)
accomodation3.register_room(member3)
accomodation3.register_room(member4)
accomodation1.make_payment(member1,1000)
accomodation2.make_payment(member2,500)
accomodation2.request_maintenance(member2,"electricity")
accomodation3.request_maintenance(member4,"hygiene")





                
        
