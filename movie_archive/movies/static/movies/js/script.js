// Перше завдання

let name = prompt("Введіть ваше ім'я:");
let num = prompt("Введіть будь-яке число:");
console.log(`Привіт, ${name}!`);
console.log(Number(num));
console.log(`Ваше число: ${num}, а його квадрат: ${Number(num) ** 2}`);


// Друге завдання


let username = prompt("Введіть ім'я користувача:");
let age = Number(prompt("Введіть вік:"));
let email = prompt("Введіть email:");
let isOnline = confirm("Ви зараз онлайн?"); 
console.log(username);
console.log(age);
console.log(email);
console.log(isOnline);

console.log(`Користувач ${username}, вік ${age}, email ${email}, зараз ${isOnline ? "онлайн" : "офлайн"}`);


// Третє завдання

let a = Number(prompt("Введіть перше число:"));
let b = Number(prompt("Введіть друге число:"));

console.log(a + b);
console.log(a - b);
console.log(a * b);
console.log(a / b);

// Четверте завдання
const celsius = Number(prompt("Введіть температуру у °C:"));
const fahrenheit = celsius * 9/5 + 32;

console.log(`${celsius}°C — це ${fahrenheit}°F`);

// П'яте завдання
let age1 = Number(prompt("Введіть вік першої людини:"));
let age2 = Number(prompt("Введіть вік другої людини:"));
let age3 = Number(prompt("Введіть вік третьої людини:"));

console.log(age1 >= 18 ? `Вік ${age1}: повнолітній` : `Вік ${age1}: неповнолітній`);
console.log(age2 >= 18 ? `Вік ${age2}: повнолітній` : `Вік ${age2}: неповнолітній`);
console.log(age3 >= 18 ? `Вік ${age3}: повнолітній` : `Вік ${age3}: неповнолітній`);


// Шосте завдання

let taskCount = Number(prompt("Скільки завдань зараз?"));

let added = Number(prompt("Скільки завдань додали?"));
taskCount += added;
console.log(taskCount);
console.log(`Залишилось ${taskCount} завдань`);

let done = Number(prompt("Скільки завдань виконали?"));
taskCount -= done;
console.log(taskCount);
console.log(`Залишилось ${taskCount} завдань`);


// Сьоме завдання

let priceA = Number(prompt("Введіть ціну товару A:"));
let priceB = Number(prompt("Введіть ціну товару B:"));

console.log(priceA > priceB ? `Товар A дорожчий (${priceA}) за товар B (${priceB})` : `Товар B дорожчий (${priceB}) за товар A (${priceA})`);


// Восьме завдання

const correctAnswer = 'Django';
const userAnswer = prompt("Який Python-фреймворк ми вивчаємо?");

console.log(userAnswer === correctAnswer ? 'Правильно!' : 'Спробуй ще раз');