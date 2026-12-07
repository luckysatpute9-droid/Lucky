def delete_folder():
    name  = input ("Tell your folder name:-")
    p = path(name)

    if not p.exits():
        print("this folder name does not exists place try again")
        delete_folder()
    else:
        p.rmdir()
        print("folder deleted successfully")    