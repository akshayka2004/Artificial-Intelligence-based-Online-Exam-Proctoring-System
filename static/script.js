//selecting all required elements
const start_btn = document.querySelector(".start_btn button");
const info_box = document.getElementById("rules-box");
const exit_btn = info_box.querySelector(".buttons .quit");
const continue_btn = info_box.querySelector(".buttons .restart");
const quiz_box = document.querySelector(".quiz_box");
const result_box = document.querySelector(".result_box");
const option_list = document.querySelector(".option_list");
const time_line = document.querySelector("header .time_line");
const timeText = document.querySelector(".timer .time_left_txt");
const timeCount = document.querySelector(".timer .timer_sec");
const waitTxt = document.querySelector(".result_box .wait_text");
const camOpen = document.querySelector(".camera")


// if startQuiz button clicked
start_btn.onclick = () => {
    info_box.classList.add("activeInfo"); //show info box
    camOpen;
};

// if exit quiz button clicked
exit_btn.onclick = () => {
    location.replace("./quiz.html");
};

// if continue quiz button clicked
continue_btn.onclick = () => {
    info_box.classList.remove("activeInfo"); //hide info box
    quiz_box.classList.add("activeQuiz") //show quiz
    showQuetions(0);
    queCounter(1);
    startTimer(15);
    startTimerLine(0);
    // cameraStart();
}

function showQuetions(index) {
    const que_text = document.querySelector(".que_text");

    // creating a new span and div tag for questions and option and passing the value using array
    let que_tag =
        "<span>" +
        questions[index].numb + ". " +
        questions[index].question +
        "</span>";

    let option_tag =
        '<div class="option"><span>' +
        questions[index].options[0] +
        "</span></div>" +
        '<div class="option"><span>' +
        questions[index].options[1] +
        "</span></div>" +
        '<div class="option"><span>' +
        questions[index].options[2] +
        "</span></div>" +
        '<div class="option"><span>' +
        questions[index].options[3] +
        "</span></div>";

    que_text.innerHTML = que_tag; //adding new span tag inside que_tag
    option_list.innerHTML = option_tag; //adding new div tag inside option_tag

    const option = option_list.querySelectorAll(".option");

    //set on-click attribute to all available options
    for (i = 0; i < option.length; i++) {
        option[i].setAttribute("onclick", "optionSelected(this)");
    }
}

let counter;
let counterLine;
let que_count = 0;
let que_numb = 1;
let userScore = 0;
let timeValue = 15;
let widthValue = 0;

let tickIconTag = '<div class="icon tick"><i class="fas fa-check"></i></div>';
let crossIconTag = '<div class="icon cross"><i class="fas fa-times"></i></div>';

function optionSelected(answer) {
    clearInterval(counter); //clear counter
    clearInterval(counterLine); //clear counterLine
    let userAns = answer.textContent; //getting user selected option
    let correcAns = questions[que_count].answer; //getting correct answer
    const allOptions = option_list.children.length; //getting all options items

    if (userAns == correcAns) {
        userScore += 1; //incrementing the user's score
        answer.classList.add("correct"); //adding green color to correct selected option
        answer.insertAdjacentHTML("beforeend", tickIconTag); //adding tick icon to correct selected option
        console.log("Correct Answer");
        console.log("Your correct answer = " + userScore);
    }
    else {
        answer.classList.add("incorrect"); //adding red color to incorrect selected option
        answer.insertAdjacentHTML("beforeend", crossIconTag); //adding cross icon to incorrect selected option
        console.log("Wrong Answer");

        for (i = 0; i < allOptions; i++) {
            if (option_list.children[i].textContent == correcAns) {
                //if there is an option which is matched to an array answer
                option_list.children[i].setAttribute("class", "option correct"); //adding green color to matched option
                option_list.children[i].insertAdjacentHTML("beforeend", tickIconTag); //adding tick icon to matched option
                console.log("Auto Selected correct answer.");
            }
        }
    }
    for (i = 0; i < allOptions; i++) {
        option_list.children[i].classList.add("disabled"); //once user select an option then disabled all options
    }
    next_btn.classList.add("show"); //show the next button if user selected any option
}

const next_btn = document.querySelector("footer .next_btn");
const bottom_ques_counter = document.querySelector("footer .total_que");

// if next ques button clicked
next_btn.onclick = () => {
    if (que_count < questions.length - 1) {
        //if question count is less than total questions
        que_count++;
        que_numb++;
        showQuetions(que_count);
        queCounter(que_numb);
        clearInterval(counter);
        clearInterval(counterLine);
        startTimer(timeValue);
        startTimerLine(widthValue);
        timeText.textContent = 'Time Left';
        next_btn.classList.remove("show");
    }
    else {
        clearInterval(counter);
        clearInterval(counterLine);
        showResult();
    }
};

function queCounter(index) {
    //creating a new span tag and passing the question number and total questions
    let totalQueCounTag =
        "<span><p>" +
        index +
        "</p> of <p>" +
        questions.length +
        "</p> Questions</span>"
    bottom_ques_counter.innerHTML = totalQueCounTag;
}

function startTimer(time) {
    counter = setInterval(timer, 1000);
    function timer() {
        timeCount.textContent = time; //changing the value of timeCount with time value
        time--; //decrement the time value

        if (time < 9) {
            //if timer is less than 9
            let addZero = timeCount.textContent;
            timeCount.textContent = "0" + addZero; //add a 0 before the time value
        }

        if (time < 0) {
            //if timer is less than 0
            clearInterval(counter);
            timeText.textContent = "Time Off"; //change the time text to timeOff
            const allOptions = option_list.children.length;
            let correcAns = questions[que_count].answer;
            for (i = 0; i < allOptions; i++) {
                if (option_list.children[i].textContent == correcAns) {
                    option_list.children[i].setAttribute("class", "option correct");
                    option_list.children[i].insertAdjacentHTML("beforeend", tickIconTag);
                    console.log("Time Off: Auto selected correct answer.");
                }
            }
            for (i = 0; i < allOptions; i++) {
                option_list.children[i].classList.add("disabled");
            }
            next_btn.classList.add("show");
        }
    }
}

function startTimerLine(time) {
    counterLine = setInterval(timer, 29);
    function timer() {
        time += 1;
        time_line.style.width = time + "px";
        if (time > 549) {
            clearInterval(counterLine);
        }
    }
}

function showResult() {
    info_box.classList.remove("activeInfo"); //hide info box
    quiz_box.classList.remove("activeQuiz"); //hide quiz box
    result_box.classList.add("activeResult"); //show result box
    const scoreText = result_box.querySelector(".score_text");

    if (userScore > 3) {
        let scoreTag =
            "<span>Congrats! You got <p>" + userScore +
            "</p> out of <p>" + questions.length +
            "</p></span>";
        scoreText.innerHTML = scoreTag;
    }
    else {
        let scoreTag =
            "<span>Nice, You got <p>" + userScore +
            "</p> out of <p>" +
            questions.length +
            "</p></span>";
        scoreText.innerHTML = scoreTag;
    }
    // Wait for 10 seconds (10000 milliseconds) and then redirect to google.com
    setTimeout(function () {
        window.location.href = 'http://127.0.0.1:5000';
    }, 10000);
}

// Security & Anti-Cheating Measures

const securityOverlay = document.getElementById('security-overlay');
const resumeBtn = document.getElementById('resume-btn');

// Function to trigger security violation
function triggerSecurityViolation(reason) {
    console.log(`Security Violation: ${reason}`);
    // securityOverlay.classList.remove('hidden'); // Uncomment if overlay exists
    alert(`Security Violation: ${reason}\nPlease stay on the tab and keep fullscreen.`);
    // Optional: Play a warning sound
    // new Audio('../static/audio/warning.mp3').play();
}

// 1. Detect Focus Loss (Tab Switch, Alt+Tab, Clicking outside)
window.addEventListener('blur', function () {
    triggerSecurityViolation("Focus Lost (Tab Switch/Snipping Tool)");
});

// 2. Detect Visibility Change (Tab Switch)
document.addEventListener('visibilitychange', function () {
    if (document.hidden) {
        triggerSecurityViolation("Tab Switched");
    }
});

// 3. Detect Fullscreen Exit
document.addEventListener('fullscreenchange', function () {
    if (!document.fullscreenElement) {
        triggerSecurityViolation("Exited Fullscreen");
    }
});

// 4. Detect PrintScreen and other Screenshot shortcuts
window.addEventListener('keyup', function (e) {
    if (e.key == 'PrintScreen') {
        navigator.clipboard.writeText(''); // Clear clipboard
        triggerSecurityViolation("PrintScreen Attempt");
    }
});

// 5. Detect specific key combinations (Win+Shift+S, Cmd+Shift+3, etc.)
window.addEventListener('keydown', function (e) {
    // Windows: Win + Shift + S
    if (e.metaKey && e.shiftKey && e.key === 's') {
        e.preventDefault();
        triggerSecurityViolation("Snipping Tool Shortcut");
    }
    // Mac: Cmd + Shift + 3/4
    if (e.metaKey && e.shiftKey && (e.key === '3' || e.key === '4')) {
        e.preventDefault();
        triggerSecurityViolation("Mac Screenshot Shortcut");
    }
});

// Resume button logic
if (resumeBtn) {
    resumeBtn.onclick = () => {
        securityOverlay.classList.add('hidden');
    };
}

// Disable right-click
document.addEventListener('contextmenu', event => event.preventDefault());

// Request Fullscreen on Start
function openFullscreen() {
    if (document.documentElement.requestFullscreen) {
        document.documentElement.requestFullscreen();
    } else if (document.documentElement.webkitRequestFullscreen) { /* Safari */
        document.documentElement.webkitRequestFullscreen();
    } else if (document.documentElement.msRequestFullscreen) { /* IE11 */
        document.documentElement.msRequestFullscreen();
    }
}


// Polling for Proctor Status
// Polling for Proctor Status
setInterval(() => {
    fetch('/proctor_status')
        .then(response => response.json())
        .then(data => {
            const overlay = document.getElementById('security-overlay');
            const overlayText = overlay.querySelector('p');
            const overlayTitle = overlay.querySelector('h2');

            const warningBanner = document.getElementById('warning-banner');
            const warningText = document.getElementById('warning-text');

            if (data.status === "VIOLATION") {
                // Blocking violation
                overlay.classList.remove('hidden');
                overlayTitle.textContent = "Proctoring Alert";
                overlayText.textContent = data.message;

                // Hide warning banner if visible
                if (warningBanner) warningBanner.classList.add('hidden');

            } else if (data.status === "WARNING") {
                // Non-blocking warning
                if (warningBanner) {
                    warningBanner.classList.remove('hidden');
                    warningText.textContent = data.message;

                    // Auto-hide after 3 seconds if status clears
                    setTimeout(() => {
                        // Only hide if status is back to OK (handled in next poll) or just hide for UX
                        // But better to let the next poll hide it if status is OK.
                        // Actually, let's just show it. The backend holds status for 3s.
                    }, 3000);
                }

                // Ensure overlay is hidden (unless manual violation)
                if (!overlay.classList.contains('manual-violation')) {
                    overlay.classList.add('hidden');
                }

            } else if (data.status === "OK") {
                // Only hide if it's not a manual security violation (like tab switch)
                if (!overlay.classList.contains('manual-violation')) {
                    overlay.classList.add('hidden');
                }
                // Hide warning banner
                if (warningBanner) warningBanner.classList.add('hidden');
            }
        })
        .catch(err => console.error("Error polling status:", err));
}, 1000); // Poll every 1 second

// System Check Logic
const systemCheckModal = document.getElementById('system-check-modal');
const startCheckBtn = document.getElementById('start-check-btn');
const proceedBtn = document.getElementById('proceed-btn');
const cameraCheckIcon = document.getElementById('camera-check-icon');
const fullscreenCheckIcon = document.getElementById('fullscreen-check-icon');

// Override the start button click
start_btn.onclick = () => {
    console.log("Start button clicked");
    // Request fullscreen immediately
    openFullscreen();

    // Show system check modal
    start_btn.style.display = 'none';
    systemCheckModal.style.display = 'block';
    systemCheckModal.classList.add("activeInfo");
};

startCheckBtn.onclick = async () => {
    // Check Camera
    try {
        // Since the backend (Flask) opens the camera, we shouldn't try to open it here 
        // as it might cause a conflict (especially on Windows).
        // Instead, we ask the backend if the camera is working.
        const response = await fetch('/check_camera');
        const data = await response.json();

        if (data.status === "OK") {
            cameraCheckIcon.textContent = '✅';
            cameraCheckIcon.style.color = 'green';
        } else {
            throw new Error("Backend reported camera not accessible");
        }
    } catch (err) {
        console.error(err);
        cameraCheckIcon.textContent = '❌';
        cameraCheckIcon.style.color = 'red';
        alert("Camera access failed! Please ensure camera is connected and not used by another app (other than this one).");
        return;
    }

    // Check Fullscreen (just check if supported)
    if (document.fullscreenEnabled) {
        fullscreenCheckIcon.textContent = '✅';
        fullscreenCheckIcon.style.color = 'green';
    } else {
        fullscreenCheckIcon.textContent = '❌';
        fullscreenCheckIcon.style.color = 'red';
        alert("Fullscreen not supported!");
        return;
    }

    startCheckBtn.style.display = 'none';
    proceedBtn.style.display = 'block';
};

proceedBtn.onclick = () => {
    // Ensure fullscreen again just in case
    openFullscreen();

    systemCheckModal.style.display = 'none';
    info_box.classList.add("activeInfo"); //show info box
    camOpen;
};

// Modify triggerSecurityViolation to add a class so polling doesn't auto-hide it
function triggerSecurityViolation(reason) {
    console.log(`Security Violation: ${reason}`);
    const overlay = document.getElementById('security-overlay');
    const overlayText = overlay.querySelector('p');
    const overlayTitle = overlay.querySelector('h2');

    overlay.classList.remove('hidden');
    overlay.classList.add('manual-violation');
    overlayTitle.textContent = "Security Violation Detected";
    overlayText.textContent = reason + "\nPlease return to the exam immediately.";

    // alert(`Security Violation: ${reason}\nPlease stay on the tab and keep fullscreen.`);
}

// Resume button logic
if (resumeBtn) {
    resumeBtn.onclick = () => {
        const overlay = document.getElementById('security-overlay');
        overlay.classList.add('hidden');
        overlay.classList.remove('manual-violation');
        openFullscreen();
    };
}
