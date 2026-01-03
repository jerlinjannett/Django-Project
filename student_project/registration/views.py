from django.shortcuts import render, redirect
from bson.objectid import ObjectId
from .db import collection

# CREATE + READ
def register(request):
    if request.method == "POST":
        data = {
            "name": request.POST["name"],
            "email": request.POST["email"],
            "age": request.POST["age"],
            "course": request.POST["course"],
        }
        collection.insert_one(data)
        return redirect("/")

    students = list(collection.find())   # convert cursor → list


    for s in students:
        s["id"] = str(s["_id"])  # convert Mongo _id → id

    return render(request, "register.html", {"students": students})


# EDIT
def edit_student(request, id):
    student = collection.find_one({"_id": ObjectId(id)})
    student["id"] = str(student["_id"])   # optional but safe

    if request.method == "POST":
        updated_data = {
            "name": request.POST["name"],
            "email": request.POST["email"],
            "age": request.POST["age"],
            "course": request.POST["course"],
        }
        collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": updated_data}
        )
        return redirect("/")

    return render(request, "edit.html", {"student": student})


# DELETE
def delete_student(request, id):
    collection.delete_one({"_id": ObjectId(id)})
    return redirect("/")
