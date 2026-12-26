const addSetForm = document.getElementById("add-set-form");
const addSetContainer = document.getElementById("add-set-container");
const displayTimeToRest = document.getElementById("timer_display");
const restTimer = document.getElementById("rest-timer");

if (addSetForm && addSetContainer && displayTimeToRest && restTimer){
    const storageKey = `rest-timer-${addSetForm.action}`;
    const restTime = Number(addSetForm.dataset.restSeconds);

    let intervalId = null;

    function startTimer(endTime){
        addSetContainer.hidden = true;
        restTimer.hidden = false;

        function updateTimer(){
            const remaining = Math.max(
                0,
                Math.ceil((endTime - Date.now()) / 1000)
            );

            displayTimeToRest.textContent = remaining;

            if (remaining <= 0){
                clearInterval(intervalId);
                intervalId = null;

                localStorage.removeItem(storageKey);
                addSetContainer.hidden = false;
                restTimer.hidden = true;
            }
        }

        updateTimer();
        intervalId = setInterval(updateTimer, 1000);
    }

    addSetForm.addEventListener("submit", () => {
        if (!Number.isFinite(restTime) || restTime <= 0) {
            return;
        }
        const endTime = Date.now() + restTime * 1000;

        localStorage.setItem(storageKey, endTime);
    });

    const savedEndTime = Number(localStorage.getItem(storageKey));

    if (savedEndTime && savedEndTime > Date.now()){
        startTimer(savedEndTime);
    }else{
        localStorage.removeItem(storageKey);
        addSetContainer.hidden = false;
        restTimer.hidden = true;
    }
}