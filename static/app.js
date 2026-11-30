(() => {
    const canvas = document.getElementById("drawing-canvas");
    const context = canvas.getContext("2d");
    const placeholder = document.getElementById("canvas-placeholder");
    const toggle = document.getElementById("continuous-toggle");
    const toggleState = document.getElementById("toggle-state");
    const clearButton = document.getElementById("clear-button");
    const recognizeButton = document.getElementById("recognize-button");
    const previewCanvas = document.getElementById("preview-canvas");
    const previewContext = previewCanvas.getContext("2d");
    const previewPlaceholder = document.getElementById("preview-placeholder");
    const statusMessage = document.getElementById("status-message");
    const knnPrediction = document.getElementById("knn-prediction");
    const knnConfidence = document.getElementById("knn-confidence");
    const svcPrediction = document.getElementById("svc-prediction");
    const svcConfidence = document.getElementById("svc-confidence");

    let hasDrawing = false;
    let isDrawing = false;
    let continuous = false;
    let busy = false;
    let generation = 0;
    let canvasVersion = 0;
    let activeController = null;
    let activePromise = null;
    let exampleController = null;
    let pauseAuto = false;

    function paintWhite() {
        context.fillStyle = "#fff";
        context.fillRect(0, 0, canvas.width, canvas.height);
    }

    function clearResults() {
        knnPrediction.textContent = "—";
        knnConfidence.textContent = "—";
        svcPrediction.textContent = "—";
        svcConfidence.textContent = "—";
        previewContext.clearRect(0, 0, 8, 8);
        previewCanvas.hidden = true;
        previewPlaceholder.hidden = false;
        statusMessage.textContent = "";
    }

    function updateControls() {
        recognizeButton.disabled = continuous || !hasDrawing || busy;
    }

    function canvasPoint(event) {
        const bounds = canvas.getBoundingClientRect();
        return {
            x: (event.clientX - bounds.left) * canvas.width / bounds.width,
            y: (event.clientY - bounds.top) * canvas.height / bounds.height,
        };
    }

    canvas.addEventListener("pointerdown", (event) => {
        if (event.button !== 0) return;
        event.preventDefault();
        canvas.setPointerCapture(event.pointerId);
        isDrawing = true;
        hasDrawing = true;
        canvasVersion += 1;
        placeholder.hidden = true;
        statusMessage.textContent = "";
        const point = canvasPoint(event);
        context.fillStyle = "#000";
        context.beginPath();
        context.arc(point.x, point.y, 22, 0, Math.PI * 2);
        context.fill();
        context.beginPath();
        context.moveTo(point.x, point.y);
        updateControls();
    });

    canvas.addEventListener("pointermove", (event) => {
        if (!isDrawing) return;
        event.preventDefault();
        const point = canvasPoint(event);
        context.strokeStyle = "#000";
        context.lineWidth = 45;
        context.lineCap = "round";
        context.lineJoin = "round";
        context.lineTo(point.x, point.y);
        context.stroke();
        context.beginPath();
        context.moveTo(point.x, point.y);
        canvasVersion += 1;
    });

    function finishStroke() {
        if (!isDrawing) return;
        isDrawing = false;
        context.beginPath();
    }
    canvas.addEventListener("pointerup", finishStroke);
    canvas.addEventListener("pointercancel", finishStroke);
    canvas.addEventListener("lostpointercapture", finishStroke);

    function canvasBlob() {
        return new Promise((resolve, reject) => {
            canvas.toBlob((blob) => {
                if (blob) resolve(blob);
                else reject(new Error("A vászon képét nem sikerült elkészíteni."));
            }, "image/png");
        });
    }

    function startRecognition(blobFactory, requestGeneration, requestVersion) {
        if (busy || !hasDrawing || requestGeneration !== generation) {
            return Promise.resolve(false);
        }

        busy = true;
        activeController = new AbortController();
        updateControls();
        const controller = activeController;
        const work = (async () => {
            try {
                const blob = await blobFactory();
                if (requestGeneration !== generation) return false;
                const response = await fetch("/api/predict", {
                    method: "POST",
                    headers: { "Content-Type": "image/png" },
                    body: blob,
                    signal: controller.signal,
                });
                const result = await response.json();
                if (!response.ok) throw new Error(result.error || "A felismerés nem sikerült.");
                if (requestGeneration !== generation || requestVersion !== canvasVersion || !hasDrawing) {
                    return false;
                }
                showResult(result);
                return true;
            } catch (error) {
                if (error.name !== "AbortError" && requestGeneration === generation) {
                    statusMessage.textContent = error.message || "A felismerés nem sikerült.";
                }
                return false;
            } finally {
                if (activeController === controller) {
                    activeController = null;
                    busy = false;
                    activePromise = null;
                    updateControls();
                }
            }
        })();
        activePromise = work;
        return work;
    }

    function showResult(result) {
        knnPrediction.textContent = result.knn.prediction;
        knnConfidence.textContent = `${(result.knn.confidence * 100).toFixed(1)}%`;
        svcPrediction.textContent = result.svc.prediction;
        svcConfidence.textContent = `${(result.svc.confidence * 100).toFixed(1)}%`;

        const pixels = previewContext.createImageData(8, 8);
        result.preview.flat().forEach((value, index) => {
            const shade = Math.round(Math.max(0, Math.min(16, value)) * 255 / 16);
            const offset = index * 4;
            pixels.data[offset] = shade;
            pixels.data[offset + 1] = shade;
            pixels.data[offset + 2] = shade;
            pixels.data[offset + 3] = 255;
        });
        previewContext.putImageData(pixels, 0, 0);
        previewCanvas.hidden = false;
        previewPlaceholder.hidden = true;
        statusMessage.textContent = "";
    }

    toggle.addEventListener("click", () => {
        continuous = !continuous;
        toggle.setAttribute("aria-checked", String(continuous));
        toggleState.textContent = continuous ? "Be" : "Ki";
        updateControls();
    });

    clearButton.addEventListener("click", () => {
        generation += 1;
        canvasVersion += 1;
        if (activeController) activeController.abort();
        if (exampleController) exampleController.abort();
        pauseAuto = false;
        hasDrawing = false;
        isDrawing = false;
        paintWhite();
        placeholder.hidden = false;
        clearResults();
        updateControls();
    });

    recognizeButton.addEventListener("click", () => {
        if (continuous || !hasDrawing || busy) return;
        startRecognition(canvasBlob, generation, canvasVersion);
    });

    async function loadExample(exampleId) {
        generation += 1;
        canvasVersion += 1;
        const requestGeneration = generation;
        pauseAuto = true;
        clearResults();
        if (activeController) activeController.abort();
        if (exampleController) exampleController.abort();
        const controller = new AbortController();
        exampleController = controller;
        try {
            const response = await fetch(`/examples/${exampleId}`, { signal: controller.signal });
            if (!response.ok) throw new Error("A mintakép nem található.");
            const blob = await response.blob();
            const image = await createImageBitmap(blob);
            if (requestGeneration !== generation) return;
            paintWhite();
            const scale = Math.min(canvas.width / image.width, canvas.height / image.height);
            const width = image.width * scale;
            const height = image.height * scale;
            context.drawImage(image, (canvas.width - width) / 2, (canvas.height - height) / 2, width, height);
            image.close();
            hasDrawing = true;
            placeholder.hidden = true;
            canvasVersion += 1;
            updateControls();

            const pendingRecognition = activePromise;
            if (pendingRecognition) await pendingRecognition;
            if (requestGeneration === generation) {
                await startRecognition(() => Promise.resolve(blob), requestGeneration, canvasVersion);
            }
        } catch (error) {
            if (error.name !== "AbortError" && requestGeneration === generation) {
                statusMessage.textContent = error.message || "A mintakép betöltése nem sikerült.";
            }
        } finally {
            if (exampleController === controller) exampleController = null;
            if (requestGeneration === generation) pauseAuto = false;
        }
    }

    document.querySelectorAll("[data-example]").forEach((button) => {
        button.addEventListener("click", () => loadExample(button.dataset.example));
    });

    setInterval(() => {
        if (continuous && hasDrawing && !busy && !pauseAuto) {
            startRecognition(canvasBlob, generation, canvasVersion);
        }
    }, 500);

    paintWhite();
    updateControls();
})();