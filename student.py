import sys
def student_details(name,usn,college,city):
    return {
        "Name":name,
        "USN":usn,
        "College":college,
        "City":city
    }

if __name__ == "__main__":
    name=sys.argv[1]
    usn=sys.argv[2]
    college=sys.argv[3]
    city=sys.argv[4]

    details=student_details(name,usn,college,city)

    print("____Student details____")
    print(details)