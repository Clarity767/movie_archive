const products = [
    {
      id: 1,
      name: "Ноутбук",
      category: "Електроніка",
      price: 35000,
      inStock: true,
      rating: 4.8,
    },
    {
      id: 2,
      name: "Смартфон",
      category: "Електроніка",
      price: 28000,
      inStock: false,
      rating: 4.7,
    },
    {
      id: 3,
      name: "Навушники",
      category: "Аксесуари",
      price: 3200,
      inStock: true,
      rating: 4.5,
    },
    {
      id: 4,
      name: "Клавіатура",
      category: "Аксесуари",
      price: 1800,
      inStock: true,
      rating: 4.3,
    },
    {
      id: 5,
      name: "Миша",
      category: "Аксесуари",
      price: 1200,
      inStock: false,
      rating: 4.1,
    },
    {
      id: 6,
      name: "Монітор",
      category: "Електроніка",
      price: 14000,
      inStock: true,
      rating: 4.9,
    },
    {
      id: 7,
      name: "Принтер",
      category: "Техніка",
      price: 7500,
      inStock: false,
      rating: 4.2,
    },
    {
      id: 8,
      name: "Вебкамера",
      category: "Техніка",
      price: 2600,
      inStock: true,
      rating: 4.4,
    },
    {
      id: 9,
      name: "Колонки",
      category: "Аксесуари",
      price: 4100,
      inStock: true,
      rating: 4.6,
    },
    {
      id: 10,
      name: "Планшет",
      category: "Електроніка",
      price: 19500,
      inStock: false,
      rating: 4.7,
    },
  ];


const names = products.map(product => product.name);
console.log(names);




const productById7 = products.find(product => product.id === 7);
console.log(productById7);




const allInStock = products.every(product => product.inStock);
console.log(allInStock); 



const electronics = products.filter(product => product.category === "Електроніка");
console.log(electronics);



const pricesIncreased = products.map(product => ({
  ...product,
  price: Math.round(product.price * 1.15),
}));
console.log(pricesIncreased);



const sortedByPriceDesc = [...products].sort((a, b) => b.price - a.price);
console.log(sortedByPriceDesc);



const topRatedProduct = products.reduce((best, current) =>
  current.rating > best.rating ? current : best
);
console.log(topRatedProduct);




const totalPrice = products.reduce((sum, product) => sum + product.price, 0);
console.log(totalPrice); 



const filteredProducts = products.filter(
  product => product.inStock && product.rating >= 4.5
);
console.log(filteredProducts);



const productStatuses = products.map(product => ({
  name: product.name,
  status: product.inStock ? "Є в наявності" : "Немає в наявності",
}));
console.log(productStatuses);