// Перше завдання 

let a = Number(prompt("Введіть перше число:"));
let b = Number(prompt("Введіть друге число:"));

let product = 1;

for (let i = a; i <= b; i = i + 1) {
    product = product * i;
}

console.log("Добуток чисел: " + product);


// Друге завдання


let a1 = Number(prompt("Введіть перше число:"));
let b1 = Number(prompt("Введіть друге число:"));

let bigger;
if (a1 > b1) {
    bigger = a1;
} else {
    bigger = b1;
}

let nsk = bigger;

while (true) {
    if (nsk % a1 == 0 && nsk % b1 == 0) {
        break;
    }
    nsk = nsk + 1;
}

console.log("НСК: " + nsk);


// Третє завдання

let n = Number(prompt("Введіть число:"));

let result = "";

for (let i = 1; i <= 100; i = i + 1) {
    if (i % n == 0) {
        result = result + i + " ";
    }
}

console.log("Кратні числа: " + result);


// Четверте завдання

let n1 = Number(prompt("Введіть число:"));

let sum = 0;

while (n > 0) {
    let lastDigit = n1 % 10;
    sum = sum + lastDigit;
    n1 = Math.floor(n / 10);
}

console.log("Сума цифр: " + sum);


// П'яте завдання

let countPositive = 0;
let countNegative = 0;
let countZero = 0;
let countDiv3 = 0;
let countDiv5 = 0;

for (let i = 1; i <= 15; i = i + 1) {
    let x = Number(prompt("Введіть число номер " + i + ":"));

    if (x > 0) {
        countPositive = countPositive + 1;
    }
    
    if (x < 0) {
        countNegative = countNegative + 1;
    }
    
    if (x == 0) {
        countZero = countZero + 1;
    }
    
    if (x % 3 == 0) {
        countDiv3 = countDiv3 + 1;
    }
    
    if (x % 5 == 0) {
        countDiv5 = countDiv5 + 1;
    }
}

console.log("Додатних: " + countPositive);
console.log("Від'ємних: " + countNegative);
console.log("Нулів: " + countZero);
console.log("Кратних 3: " + countDiv3);
console.log("Кратних 5: " + countDiv5);


// Шосте завдання

let answer = "так";

while (answer === "так") {
    let temp = +prompt("Введіть температуру:");
    let type = prompt("C - у Фаренгейти, F - у Цельсії");

    if (type === "C" || type === "c") {
        console.log(temp * 9 / 5 + 32);
    } else if (type === "F" || type === "f") {
        console.log((temp - 32) * 5 / 9);
    }

    answer = prompt("Ще раз? (так/ні)");
}

console.log("Кінець програми.");