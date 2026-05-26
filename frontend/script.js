async function generateAI() {

    let input = document.getElementById("inputText").value;

    let response = await fetch(
        "http://127.0.0.1:5000/generate",
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                input: input
            })
        }
    );

    let data = await response.json();

    document.getElementById("output").innerHTML =
        data.response;
}