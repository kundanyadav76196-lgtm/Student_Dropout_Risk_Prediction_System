function showMessage() {
    alert("Student Data Saved Successfully!");
}

function riskLevel(attendance, marks) {

    if (attendance < 75 && marks < 40) {
        return "High Risk";
    }

    else if (attendance < 75) {
        return "Medium Risk";
    }

    else {
        return "Low Risk";
    }

}