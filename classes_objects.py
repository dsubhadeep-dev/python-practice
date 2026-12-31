class student:
    college = 'Adamas University'

    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.__marks = marks #private

    def display_details(self):
        """-------display student's details-------"""
        print(f"name: {self.name}")
        print(f'roll: {self.roll}')
        print(f'college: {student.college}')
        print(f'marks: {self.__marks}')
        
    def update_marks(self, new_marks):
        '''-----update marks only when they are within the valid range-----'''
        if 0<=new_marks<=100:
            self.__marks = new_marks
            print("marks updated successfully.")
        else:
            print("marks must be between 0 and 100.")
            
    def get_marks(self):
        '''return marks through a method.'''
        return self.__marks
    
def main():
    student1 = student('rahul', 101, 92)
    student2 = student('amit', 102, 90)
    
    print('student 1:')
    student1.display_details()
    
    print("\nstudent 2:")
    student2.display_details()
    
    print("\nupdating student 1's marks...")
    student1.update_marks(91)
    print("updated marks of student 1: ",student1.get_marks())
    
if __name__ == "__main__":
    main()