import * as readline from "node:readline/promises";

// create interface for a patient with propterties like patientId, name, age and medicalHistory
interface Patient {
    patientId: string;
    name: string;
    age: number;
    medicalHistory: string[];
}

// create a function to add a new patient to an array of patients
function addPatient(patients: Patient[], newPatient: Patient): Patient[] {
    patients.push(newPatient);
    return patients;
}

//create a function to display details of all patients in the array
function displayPatients(patients: Patient[]): void {
    patients.forEach((patient) => {
        console.log(`Patient ID: ${patient.patientId}`);
        console.log(`Name: ${patient.name}`);
        console.log(`Age: ${patient.age}`);
        console.log(`Medical History: ${patient.medicalHistory.join(", ")}`);
        console.log("---------------------------");
    });
}

// array of patients, filled using addPatient
const patients: Patient[] = [];

addPatient(patients, {
    patientId: "P002",
    name: "Jane Smith",
    age: 45,
    medicalHistory: ["Asthma", "Diabetes"],
});

// Use a for loop to iterate through the array of patients and display their details
for (let i = 0; i < patients.length; i++) {
    const patient = patients[i];
    console.log(`Patient ID: ${patient.patientId}`);
    console.log(`Name: ${patient.name}`);
    console.log(`Age: ${patient.age}`);
    console.log(`Medical History: ${patient.medicalHistory.join(", ")}`);
    if (patient.age > 60) {
        console.log(`${patient.name} is a senior citizen.`);
    }
    for (const condition of patient.medicalHistory) {
        switch (condition) {
            case "Diabetes":
                console.log(`${patient.name} has Diabetes.`);
                break;
            case "Hypertension":
                console.log(`${patient.name} has Hypertension.`);
                break;
            default:
                console.log(`${patient.name} has ${condition}.`);
        }
    }
    console.log("---------------------------");
}


// another function and use while loop to allow the user to add multiple patients until they choose to stop
async function addMultiplePatients(patients: Patient[]): Promise<void> {
    const rl = readline.createInterface({ input: process.stdin, output: process.stdout });

    let addMore = true;
    while (addMore) {
        const patientId = await rl.question("Enter patient ID: ");
        const name = await rl.question("Enter patient name: ");
        const age = parseInt(await rl.question("Enter patient age: ")) || 0;
        const historyInput = await rl.question("Enter medical history (comma separated): ");
        const medicalHistory = historyInput ? historyInput.split(",").map((item) => item.trim()) : [];

        addPatient(patients, { patientId, name, age, medicalHistory });

        const answer = await rl.question("Do you want to add another patient? (y/n): ");
        addMore = answer.trim().toLowerCase() === "y";
    }

    rl.close();
}

addMultiplePatients(patients).then(() => displayPatients(patients));
