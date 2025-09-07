### grow plant
## this is not a actual data i will be custumizing later, 
def plant():
    plant = {
        "root" : ["10th","12th"], ## -> expctional case
        "12th" : ["science", "commerece",], ## -> exptional case
        "science":["computer_science", "biology","pure_science", "phycial_edu/bio"],
        "commerece":["arts"],
        "computer_science":["batch-engineer", "b-tech",],  ##-> expctional case
        "batch-engineer" : ["computer-science and engineering", "AIML", "mech", "civil", "ECE", "IC"],
        "computer-science and engineering" : ["cyper-security", "cloud-computing", "AR-VR", "software-engineer", "app-dev", "full-stack"],
        "b-tech" : ["b-tech courcse are not added in my tree structure"],
        "arts" : ["arts courcse are not added in my tree structure"],

        ## still data should be added hear
    } 
    return plant


if __name__ == "__main__":
    print(plant())
