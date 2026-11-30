
from student import student_details

def test_student_details():
    result = student_details("Rahul","01FE001","KLE College","Hubli","rahul@gmail.com")

    print(result)
    assert result["Name"] == "Rahul"
    assert result["USN"] == "01FE001"
    assert result["College"] == "KLE College"
    assert result["City"] == "Hubli"
    assert result["Email"] == "rahul@gmail.com"
