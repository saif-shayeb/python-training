import sys

if len(sys.argv) < 4:
    print("usage: python app.py firstName LastName email Gpa")
else:
    name = sys.argv[1] + " " + sys.argv[2]
    email = sys.argv[3]
    gpa = sys.argv[4]

    print(
        """
    ==============================
            Student Card
    ==============================
    Name : {}
    Email: {}
    GPA  : {}
    ==============================
    """.format(
            name, email, gpa
        )
    )
