const form = document.querySelector("#chat-form");
const input = document.querySelector("#message-input");
const sendButton = document.querySelector("#send-button");
const messages = document.querySelector("#messages");

function addMessage(text, sender, isError = false, safeHtml = null) {
  const message = document.createElement("div");
  message.className = `message ${sender}-message${isError ? " error-message" : ""}`;

  if (sender === "assistant") {
    const avatar = document.createElement("div");
    avatar.className = "message-avatar";
    avatar.setAttribute("aria-hidden", "true");
    avatar.textContent = isError ? "!" : "☀";
    message.append(avatar);
  }

  const content = document.createElement("p");
  if (sender === "assistant" && !isError && typeof safeHtml === "string") {
    content.innerHTML = safeHtml;
  } else {
    content.textContent = text;
  }
  message.append(content);
  messages.append(message);
  messages.scrollTop = messages.scrollHeight;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const text = input.value.trim();
  if (!text) return;

  addMessage(text, "user");
  input.value = "";
  input.disabled = true;
  sendButton.disabled = true;

  try {
    const response = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text }),
    });
    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.error || "The assistant could not respond.");
    }

    addMessage(result.response, "assistant", false, result.html);
  } catch (error) {
    addMessage(error.message || "Unable to reach the assistant. Please try again.", "assistant", true);
  } finally {
    input.disabled = false;
    sendButton.disabled = false;
    input.focus();
  }
});
