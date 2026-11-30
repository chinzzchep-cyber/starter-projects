const form = document.querySelector("#task-form");
const input = document.querySelector("#task-input");
const list = document.querySelector("#task-list");

form.addEventListener("submit", (event) => {
  event.preventDefault();

  const text = input.value.trim();
  if (!text) return;

  const item = document.createElement("li");
  const label = document.createElement("span");
  const remove = document.createElement("button");

  label.textContent = text;
  remove.textContent = "Remove";

  label.addEventListener("click", () => {
    item.classList.toggle("completed");
  });

  remove.addEventListener("click", () => item.remove());

  item.append(label, remove);
  list.append(item);
  input.value = "";
  input.focus();
});
