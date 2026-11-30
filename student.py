import sys
def student_details(name,usn,college,city,email):
    return {
        "Name":name,
        "USN":usn,
        "College":college,
        "City":city,
        "Email":email
    }

if __name__ == "__main__":
    name=sys.argv[1]
    usn=sys.argv[2]
    college=sys.argv[3]
    city=sys.argv[4]
    email=sys.argv[5]
    details=student_details(name,usn,college,city,email)

    print("____Student details____")
    print(details)