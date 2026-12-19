//list of variables related to healthcare patients data
let patientId: string = "P12345";
let patientName: string = "John Doe";
let patientAge: number = 30;
let patientAddress: string = "123 Main St";
let patientEmail: string = "john.doe@example.com";
let patientGender: string = "Male";
let patientMedicalHistory: string[] = ["Hypertension", "Diabetes"];
let patientCurrentCondition: string = "Stable";

//print type of each variable
console.log(typeof patientId);
console.log(typeof patientName);
console.log(typeof patientAge);
console.log(typeof patientAddress);
console.log(typeof patientEmail);
console.log(typeof patientGender);
console.log(typeof patientMedicalHistory);
console.log(typeof patientCurrentCondition);

//object and array of objects for patient information
interface Patient {
    id: string;
    name: string;
    age: number;
    address: string;
    email: string;
    gender: string;
    medicalHistory: string[];
    currentCondition: string;
}

let patient: Patient = {
    id: patientId,
    name: patientName,
    age: patientAge,
    address: patientAddress,
    email: patientEmail,
    gender: patientGender,
    medicalHistory: patientMedicalHistory,
    currentCondition: patientCurrentCondition,
};

let patients: Patient[] = [
    patient,
    {
        id: "P12346",
        name: "Jane Smith",
        age: 45,
        address: "456 Oak Ave",
        email: "jane.smith@example.com",
        gender: "Female",
        medicalHistory: ["Asthma"],
        currentCondition: "Under observation",
    },
];

console.log(patient);
console.log(patients);