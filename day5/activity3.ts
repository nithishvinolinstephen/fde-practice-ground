//Call the GET request using fetch to retrieve the single or multiple invoices and validate the response format using interface
interface Invoice {
    invoice_id: string;
    vendor: string;
    amount: number;
    approval: string;
    status: string;
}

async function fetchInvoices() {
   const response = await fetch('http://127.0.0.1:8000/invoices');
    if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
    }
    const invoices: Invoice[] = await response.json();
    console.log(invoices);
    console.log("---------------------------");
}



async function fetchInvoiceById(invoiceId: string) {
    const response = await fetch(`http://127.0.0.1:8000/invoices/${invoiceId}`);
    if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
    }
    const invoice: Invoice = await response.json();
    console.log(invoice);
    console.log("---------------------------");
    return invoice;
}

async function fetchMultipleInvoices() {
    const invoiceIds = ['INV-101', 'INV-104', 'INV-103'];
    const results = await Promise.allSettled(invoiceIds.map(id => fetchInvoiceById(id)));

    results.forEach((result, i) => {
        if (result.status === 'fulfilled') {
            console.log(result.value);
        } else {
            console.log(`${invoiceIds[i]} failed: ${result.reason.message}`);
        }
    });
    console.log("---------------------------");
}

// fetchInvoices();
// fetchInvoiceById('INV-101');
fetchMultipleInvoices().catch(err => console.error(err.message));
