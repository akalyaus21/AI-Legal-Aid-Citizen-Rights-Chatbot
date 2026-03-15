async function sendMessage(){

let inputBox = document.getElementById("userInput");
let message = inputBox.value.trim();

let chatbox = document.getElementById("chatbox");

if(message === ""){
return;
}

// USER MESSAGE
chatbox.innerHTML += "<div class='user'>You: " + message + "</div>";

try{

let response = await fetch("/ask",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
question:message
})
});

let data = await response.json();

// BOT MESSAGE
chatbox.innerHTML += "<div class='bot'>Bot: " + data.answer + "</div>";

}
catch(error){

chatbox.innerHTML += "<div class='bot'>Bot: Server error. Please try again.</div>";

}

// CLEAR INPUT
inputBox.value = "";

// AUTO SCROLL
chatbox.scrollTop = chatbox.scrollHeight;

}


// ENTER KEY SUPPORT
document.getElementById("userInput").addEventListener("keypress", function(event){

if(event.key === "Enter"){
sendMessage();
}

});


// VOICE SEARCH
function startVoice(){

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

if(!SpeechRecognition){
alert("Voice recognition not supported in this browser");
return;
}

const recognition = new SpeechRecognition();

recognition.lang = "en-IN";
recognition.interimResults = false;

recognition.onresult = function(event){

document.getElementById("userInput").value =
event.results[0][0].transcript;

};

recognition.onerror = function(event){
console.log("Voice error:", event.error);
};

recognition.start();

}


// DARK / LIGHT MODE
function toggleMode(){

document.body.classList.toggle("dark-mode");

}