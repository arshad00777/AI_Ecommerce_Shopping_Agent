import React,{useState,useEffect} from 'react';import Navbar from './components/Navbar';import Advanced from './components/Advanced';import {api} from './services/api';
import Home from "./pages/Home";
import Products from "./pages/Products";
import Login from "./pages/Login";
import Register from "./pages/Register";
import Cart from "./pages/Cart";
import Wishlist from "./pages/Wishlist";
import Checkout from "./pages/Checkout";
import CustomerDashboard from "./pages/CustomerDashboard";
import SellerDashboard from "./pages/SellerDashboard";
import AdminDashboard from "./pages/AdminDashboard";
export default function App(){const [page,go]=useState('Home'),[role,R]=useState(localStorage.role||''),[products,S]=useState([]),[msg,notify]=useState(''),[query,setQuery]=useState('');const run=async(fn)=>{try{notify('');await fn()}catch(e){notify(e.message)}};const refresh=async()=>S(await api('products'));useEffect(()=>{run(refresh)},[]);const login=r=>{localStorage.token=r.token;localStorage.role=r.role;R(r.role)};const logout=()=>{localStorage.removeItem('token');localStorage.removeItem('role');R('');go('Home')};const pages={Home,Products,Login,Register,Cart,Wishlist,Checkout,Advanced,Dashboard:role==='admin'?AdminDashboard:role==='seller'?SellerDashboard:CustomerDashboard};const Page=pages[page]||Home;return <><Navbar {...{go,role,logout}}/><main>{msg&&<aside role="status">{msg}</aside>}<Page key={page} {...{api,run,go,role,products,notify,login,refresh,query,setQuery}}/></main></>}
