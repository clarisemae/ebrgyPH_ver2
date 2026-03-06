document.addEventListener("DOMContentLoaded", () => {
  const chatButton = document.getElementById("chatbot-button");
  const chatWindow = document.getElementById("chatbot-window");
  const chatClose = document.getElementById("chatbot-close");
  const chatForm = document.getElementById("chatbot-form");
  const chatInput = document.getElementById("chatbot-input");
  const chatMessages = document.getElementById("chatbot-messages");

  // Format message function (your existing code)
  function formatMessage(message) {
    // Step 1: Bold and capitalize words inside **...**
    message = message.replace(/\*\*([^*]+)\*\*/g, (match, p1) => {
      return `<strong>${p1.toUpperCase()}</strong>`; // Capitalize and bold the text
    });

    // Step 2: Handle bullet points
    // Split the message by newlines and treat only lines starting with '*' as bullet points
    message = message
      .split("\n")
      .map((line) => {
        if (line.trim().startsWith("*")) {
          // Convert lines starting with '*' to list items
          return `<li>${line.replace(/^\*+/g, "").trim()}</li>`; // Remove the leading '*' and trim extra spaces
        }
        return line; // Leave other lines as is
      })
      .join("<br>"); // Join the lines with <br> to preserve line breaks

    // Wrap the bullet points in <ul> tag (only those that were converted to <li>)
    message = message
      .replace(/<li>/g, "<ul><li>")
      .replace(/<\/li>/g, "</li></ul>");

    // Step 3: Additional formatting (for links, breaks, etc.)
    message = message.replace(
      /(https?:\/\/[^\s]+)/g,
      '<a href="$1" target="_blank">Click here</a>'
    );

    return message;
  }

  // Append message with label
  function appendMessage(text, sender) {
    const messageDiv = document.createElement("div");
    messageDiv.classList.add("message");
    messageDiv.classList.add(
      sender === "user" ? "user-message" : "bot-message"
    );

    const labelDiv = document.createElement("div");
    labelDiv.classList.add("label");
    labelDiv.textContent = sender === "user" ? "You" : "Chatbot";

    messageDiv.appendChild(labelDiv);

    if (sender === "bot") {
      messageDiv.innerHTML += formatMessage(text);
    } else {
      messageDiv.appendChild(document.createTextNode(text));
    }

    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
  }

  // Initialize chat with welcome message if empty
  function initializeChat() {
    if (chatMessages.children.length === 0) {
      setTimeout(() => {
        appendMessage(
          "Hello! 👋 How can I assist you today? Feel free to ask me anything.",
          "bot"
        );
      }, 2000); // 2000 milliseconds = 2 seconds delay
    }
  }

  // Toggle chat window visibility & initialize welcome message
  chatButton.addEventListener("click", () => {
    if (
      chatWindow.style.display === "none" ||
      chatWindow.style.display === ""
    ) {
      chatWindow.style.display = "flex";
      chatInput.focus();
      initializeChat();
    } else {
      chatWindow.style.display = "none";
    }
  });

  // Close button hides chat window
  chatClose.addEventListener("click", () => {
    chatWindow.style.display = "none";
  });

  // Handle form submit with bot thinking indicator
  chatForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    const userMessage = chatInput.value.trim();
    if (!userMessage) return;

    appendMessage(userMessage, "user");
    chatInput.value = "";

    // Show "typing..." indicator
    const existingThinking = document.querySelector(".bot-thinking");
    if (existingThinking) existingThinking.remove();

    const botThinkingDiv = document.createElement("div");
    botThinkingDiv.classList.add("bot-thinking");
    botThinkingDiv.textContent = "typing...";
    chatMessages.appendChild(botThinkingDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    try {
      const response = await fetch("http://localhost:5000/questions", {
        method: "POST",
        headers: {
          "Content-Type": "application/x-www-form-urlencoded",
        },
        body: new URLSearchParams({ user_input: userMessage }),
      });

      if (!response.ok) {
        throw new Error("Network response was not ok");
      }

      const data = await response.json();

      // Remove "typing..." indicator after getting response
      const botThinkingDivAfter = document.querySelector(".bot-thinking");
      if (botThinkingDivAfter) {
        botThinkingDivAfter.remove();
      }

      if (data.error) {
        appendMessage("Error: " + data.error, "bot");
      } else {
        appendMessage(data.response, "bot");
      }
    } catch (err) {
      // Remove "typing..." indicator in case of error
      const botThinkingDivAfter = document.querySelector(".bot-thinking");
      if (botThinkingDivAfter) {
        botThinkingDivAfter.remove();
      }

      appendMessage("Error: " + err.message, "bot");
    }
  });
});

document.addEventListener("DOMContentLoaded", () => {
  const burgerMenu = document.getElementById("burger-menu");
  const burgerDropdown = document.getElementById("burger-dropdown");

  burgerMenu.addEventListener("click", () => {
    // Toggle 'active' class or toggle display style
    if (burgerDropdown.style.display === "flex") {
      burgerDropdown.style.display = "none";
      burgerMenu.setAttribute("aria-expanded", "false");
    } else {
      burgerDropdown.style.display = "flex";
      burgerMenu.setAttribute("aria-expanded", "true");
    }
  });
});
