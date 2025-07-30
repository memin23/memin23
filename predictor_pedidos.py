import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkinter.scrolledtext import ScrolledText
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, r2_score
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import seaborn as sns
from datetime import datetime, timedelta
import pickle
import os

class PredictorPedidos:
    def __init__(self, root):
        self.root = root
        self.root.title("Predictor de Pedidos - Sistema Inteligente")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Variables
        self.df = None
        self.model = None
        self.label_encoders = {}
        self.feature_columns = ['pulperia_encoded', 'semana_mes', 'lugar_encoded', 'mes', 'dia_semana']
        
        # Configurar estilo
        self.setup_style()
        
        # Crear interfaz
        self.create_widgets()
        
        # Cargar datos de ejemplo si existen
        self.load_sample_data()
    
    def setup_style(self):
        """Configurar estilos de la aplicación"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar colores personalizados
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'), background='#f0f0f0')
        style.configure('Subtitle.TLabel', font=('Arial', 12, 'bold'), background='#f0f0f0')
        style.configure('Custom.TButton', font=('Arial', 10, 'bold'))
    
    def create_widgets(self):
        """Crear todos los widgets de la interfaz"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Título
        title_label = ttk.Label(main_frame, text="🛒 Predictor de Pedidos", style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Frame de datos
        self.create_data_frame(main_frame)
        
        # Frame de predicción
        self.create_prediction_frame(main_frame)
        
        # Frame de resultados
        self.create_results_frame(main_frame)
        
        # Frame de gráficos
        self.create_chart_frame(main_frame)
    
    def create_data_frame(self, parent):
        """Crear frame para manejo de datos"""
        data_frame = ttk.LabelFrame(parent, text="📊 Gestión de Datos", padding="10")
        data_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Botones de datos
        ttk.Button(data_frame, text="Cargar Datos CSV", 
                  command=self.load_data, style='Custom.TButton').grid(row=0, column=0, padx=5)
        
        ttk.Button(data_frame, text="Generar Datos de Ejemplo", 
                  command=self.generate_sample_data, style='Custom.TButton').grid(row=0, column=1, padx=5)
        
        ttk.Button(data_frame, text="Entrenar Modelo", 
                  command=self.train_model, style='Custom.TButton').grid(row=0, column=2, padx=5)
        
        ttk.Button(data_frame, text="Guardar Modelo", 
                  command=self.save_model, style='Custom.TButton').grid(row=0, column=3, padx=5)
        
        ttk.Button(data_frame, text="Cargar Modelo", 
                  command=self.load_model, style='Custom.TButton').grid(row=0, column=4, padx=5)
        
        # Estado de datos
        self.data_status = ttk.Label(data_frame, text="Sin datos cargados", foreground='red')
        self.data_status.grid(row=1, column=0, columnspan=5, pady=10)
    
    def create_prediction_frame(self, parent):
        """Crear frame para predicciones"""
        pred_frame = ttk.LabelFrame(parent, text="🔮 Realizar Predicción", padding="10")
        pred_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Campos de entrada
        fields = [
            ("Fecha:", "fecha"),
            ("Pulpería:", "pulperia"),
            ("Semana del Mes (1-4):", "semana_mes"),
            ("Lugar:", "lugar"),
            ("Producto:", "producto")
        ]
        
        self.prediction_vars = {}
        
        for i, (label, var_name) in enumerate(fields):
            ttk.Label(pred_frame, text=label).grid(row=i, column=0, sticky=tk.W, pady=2)
            
            if var_name == "fecha":
                self.prediction_vars[var_name] = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
                entry = ttk.Entry(pred_frame, textvariable=self.prediction_vars[var_name], width=20)
            elif var_name == "semana_mes":
                self.prediction_vars[var_name] = tk.StringVar(value="1")
                entry = ttk.Spinbox(pred_frame, from_=1, to=4, textvariable=self.prediction_vars[var_name], width=18)
            else:
                self.prediction_vars[var_name] = tk.StringVar()
                entry = ttk.Entry(pred_frame, textvariable=self.prediction_vars[var_name], width=20)
            
            entry.grid(row=i, column=1, sticky=(tk.W, tk.E), padx=10, pady=2)
        
        # Botón de predicción
        ttk.Button(pred_frame, text="🎯 Predecir Cantidad", 
                  command=self.make_prediction, style='Custom.TButton').grid(row=len(fields), column=0, columnspan=2, pady=20)
        
        pred_frame.columnconfigure(1, weight=1)
    
    def create_results_frame(self, parent):
        """Crear frame para mostrar resultados"""
        results_frame = ttk.LabelFrame(parent, text="📈 Resultados y Estadísticas", padding="10")
        results_frame.grid(row=2, column=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10), padx=(10, 0))
        
        # Área de texto para resultados
        self.results_text = ScrolledText(results_frame, width=40, height=15, wrap=tk.WORD)
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
    
    def create_chart_frame(self, parent):
        """Crear frame para gráficos"""
        chart_frame = ttk.LabelFrame(parent, text="📊 Visualizaciones", padding="10")
        chart_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Frame para matplotlib
        self.chart_frame = chart_frame
        
        parent.rowconfigure(3, weight=1)
        chart_frame.columnconfigure(0, weight=1)
        chart_frame.rowconfigure(0, weight=1)
    
    def load_data(self):
        """Cargar datos desde archivo CSV"""
        file_path = filedialog.askopenfilename(
            title="Seleccionar archivo CSV",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                self.df = pd.read_csv(file_path)
                self.process_data()
                self.data_status.config(text=f"✅ Datos cargados: {len(self.df)} registros", foreground='green')
                self.show_data_summary()
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar datos: {str(e)}")
    
    def generate_sample_data(self):
        """Generar datos de ejemplo"""
        np.random.seed(42)
        
        # Datos de ejemplo
        pulperias = ['Pulpería Central', 'Pulpería Norte', 'Pulpería Sur', 'Pulpería Este', 'Pulpería Oeste']
        lugares = ['Centro', 'Zona Norte', 'Zona Sur', 'Zona Este', 'Zona Oeste']
        productos = ['Producto A', 'Producto B', 'Producto C', 'Producto D', 'Producto E']
        
        n_samples = 1000
        data = []
        
        base_date = datetime(2023, 1, 1)
        
        for i in range(n_samples):
            fecha = base_date + timedelta(days=np.random.randint(0, 365))
            pulperia = np.random.choice(pulperias)
            lugar = np.random.choice(lugares)
            producto = np.random.choice(productos)
            semana_mes = (fecha.day - 1) // 7 + 1
            
            # Simular patrones realistas
            base_demand = np.random.normal(100, 30)
            
            # Factor estacional
            month_factor = 1 + 0.3 * np.sin(2 * np.pi * fecha.month / 12)
            
            # Factor de día de la semana
            weekday_factor = 1.2 if fecha.weekday() < 5 else 0.8
            
            # Factor de pulpería
            pulperia_factor = {'Pulpería Central': 1.3, 'Pulpería Norte': 1.1, 
                             'Pulpería Sur': 0.9, 'Pulpería Este': 1.0, 'Pulpería Oeste': 0.8}[pulperia]
            
            cantidad = max(1, int(base_demand * month_factor * weekday_factor * pulperia_factor))
            
            data.append({
                'fecha': fecha.strftime('%Y-%m-%d'),
                'pulperia': pulperia,
                'semana_mes': semana_mes,
                'lugar': lugar,
                'pedido': producto,
                'cantidad_total': cantidad
            })
        
        self.df = pd.DataFrame(data)
        self.process_data()
        self.data_status.config(text=f"✅ Datos generados: {len(self.df)} registros", foreground='green')
        self.show_data_summary()
        
        # Guardar datos de ejemplo
        self.df.to_csv('datos_ejemplo.csv', index=False)
        messagebox.showinfo("Éxito", "Datos de ejemplo generados y guardados en 'datos_ejemplo.csv'")
    
    def process_data(self):
        """Procesar datos para el modelo"""
        if self.df is None:
            return
        
        # Convertir fecha
        self.df['fecha'] = pd.to_datetime(self.df['fecha'])
        self.df['mes'] = self.df['fecha'].dt.month
        self.df['dia_semana'] = self.df['fecha'].dt.dayofweek
        
        # Codificar variables categóricas
        categorical_columns = ['pulperia', 'lugar', 'pedido']
        
        for col in categorical_columns:
            if col in self.df.columns:
                le = LabelEncoder()
                self.df[f'{col}_encoded'] = le.fit_transform(self.df[col])
                self.label_encoders[col] = le
    
    def train_model(self):
        """Entrenar el modelo de predicción"""
        if self.df is None:
            messagebox.showerror("Error", "Primero debe cargar datos")
            return
        
        try:
            # Preparar características
            X = self.df[self.feature_columns]
            y = self.df['cantidad_total']
            
            # Dividir datos
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            
            # Entrenar modelo
            self.model = RandomForestRegressor(n_estimators=100, random_state=42)
            self.model.fit(X_train, y_train)
            
            # Evaluar modelo
            y_pred = self.model.predict(X_test)
            mae = mean_absolute_error(y_test, y_pred)
            r2 = r2_score(y_test, y_pred)
            
            # Mostrar resultados
            results = f"""
🎯 MODELO ENTRENADO EXITOSAMENTE

📊 Métricas de Evaluación:
• Error Absoluto Medio (MAE): {mae:.2f}
• Coeficiente R²: {r2:.3f}
• Precisión: {r2*100:.1f}%

📈 Importancia de Características:
"""
            
            # Importancia de características
            feature_names = ['Pulpería', 'Semana del Mes', 'Lugar', 'Mes', 'Día de la Semana']
            importances = self.model.feature_importances_
            
            for name, importance in zip(feature_names, importances):
                results += f"• {name}: {importance:.3f}\n"
            
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, results)
            
            # Crear gráfico de importancia
            self.plot_feature_importance(feature_names, importances)
            
            messagebox.showinfo("Éxito", f"Modelo entrenado con R² = {r2:.3f}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al entrenar modelo: {str(e)}")
    
    def make_prediction(self):
        """Realizar predicción"""
        if self.model is None:
            messagebox.showerror("Error", "Primero debe entrenar o cargar un modelo")
            return
        
        try:
            # Obtener valores de entrada
            fecha_str = self.prediction_vars['fecha'].get()
            pulperia = self.prediction_vars['pulperia'].get()
            semana_mes = int(self.prediction_vars['semana_mes'].get())
            lugar = self.prediction_vars['lugar'].get()
            producto = self.prediction_vars['producto'].get()
            
            if not all([fecha_str, pulperia, lugar, producto]):
                messagebox.showerror("Error", "Todos los campos son obligatorios")
                return
            
            # Procesar fecha
            fecha = datetime.strptime(fecha_str, '%Y-%m-%d')
            mes = fecha.month
            dia_semana = fecha.weekday()
            
            # Codificar variables categóricas
            try:
                pulperia_encoded = self.label_encoders['pulperia'].transform([pulperia])[0]
                lugar_encoded = self.label_encoders['lugar'].transform([lugar])[0]
            except KeyError:
                messagebox.showerror("Error", "Valor no encontrado en los datos de entrenamiento")
                return
            
            # Crear array de características
            features = np.array([[pulperia_encoded, semana_mes, lugar_encoded, mes, dia_semana]])
            
            # Realizar predicción
            prediccion = self.model.predict(features)[0]
            
            # Calcular intervalos de confianza (aproximado)
            # Usar predicciones de todos los árboles para estimar incertidumbre
            tree_predictions = np.array([tree.predict(features)[0] for tree in self.model.estimators_])
            std_pred = np.std(tree_predictions)
            
            intervalo_inferior = max(0, prediccion - 1.96 * std_pred)
            intervalo_superior = prediccion + 1.96 * std_pred
            
            # Mostrar resultados
            result_text = f"""
🎯 PREDICCIÓN REALIZADA

📋 Datos de Entrada:
• Fecha: {fecha_str}
• Pulpería: {pulperia}
• Semana del Mes: {semana_mes}
• Lugar: {lugar}
• Producto: {producto}

📊 Resultado:
• Cantidad Predicha: {prediccion:.0f} unidades
• Intervalo de Confianza (95%): 
  {intervalo_inferior:.0f} - {intervalo_superior:.0f} unidades

📈 Recomendaciones:
"""
            
            if prediccion < 50:
                result_text += "• Demanda BAJA - Considerar reducir inventario\n"
            elif prediccion < 150:
                result_text += "• Demanda MEDIA - Mantener inventario normal\n"
            else:
                result_text += "• Demanda ALTA - Considerar aumentar inventario\n"
            
            # Análisis estacional
            if mes in [11, 12, 1]:
                result_text += "• Época de alta demanda (fin de año)\n"
            elif mes in [6, 7, 8]:
                result_text += "• Época de demanda media (invierno)\n"
            
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, result_text)
            
            # Crear gráfico de predicción
            self.plot_prediction_analysis(prediccion, intervalo_inferior, intervalo_superior)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error en predicción: {str(e)}")
    
    def plot_feature_importance(self, feature_names, importances):
        """Crear gráfico de importancia de características"""
        # Limpiar frame anterior
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Crear gráfico de barras
        bars = ax.bar(feature_names, importances, color='skyblue', edgecolor='navy', alpha=0.7)
        
        # Personalizar gráfico
        ax.set_title('Importancia de Características en el Modelo', fontsize=14, fontweight='bold')
        ax.set_ylabel('Importancia', fontsize=12)
        ax.set_xlabel('Características', fontsize=12)
        
        # Rotar etiquetas del eje x
        plt.xticks(rotation=45, ha='right')
        
        # Agregar valores en las barras
        for bar, importance in zip(bars, importances):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.01,
                   f'{importance:.3f}', ha='center', va='bottom')
        
        plt.tight_layout()
        
        # Integrar en tkinter
        canvas = FigureCanvasTkAgg(fig, self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    
    def plot_prediction_analysis(self, prediccion, intervalo_inferior, intervalo_superior):
        """Crear gráfico de análisis de predicción"""
        # Limpiar frame anterior
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        
        # Gráfico 1: Predicción con intervalo de confianza
        ax1.bar(['Predicción'], [prediccion], color='lightgreen', alpha=0.7, label='Predicción')
        ax1.errorbar(['Predicción'], [prediccion], 
                    yerr=[[prediccion - intervalo_inferior], [intervalo_superior - prediccion]], 
                    fmt='o', color='red', capsize=10, capthick=2, label='Intervalo 95%')
        
        ax1.set_title('Predicción con Intervalo de Confianza', fontweight='bold')
        ax1.set_ylabel('Cantidad')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Gráfico 2: Distribución histórica si hay datos
        if self.df is not None:
            ax2.hist(self.df['cantidad_total'], bins=30, alpha=0.7, color='lightblue', edgecolor='black')
            ax2.axvline(prediccion, color='red', linestyle='--', linewidth=2, label=f'Predicción: {prediccion:.0f}')
            ax2.set_title('Distribución Histórica de Cantidades', fontweight='bold')
            ax2.set_xlabel('Cantidad')
            ax2.set_ylabel('Frecuencia')
            ax2.legend()
            ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Integrar en tkinter
        canvas = FigureCanvasTkAgg(fig, self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    
    def show_data_summary(self):
        """Mostrar resumen de datos"""
        if self.df is None:
            return
        
        summary = f"""
📊 RESUMEN DE DATOS

📈 Estadísticas Generales:
• Total de registros: {len(self.df)}
• Rango de fechas: {self.df['fecha'].min().strftime('%Y-%m-%d')} a {self.df['fecha'].max().strftime('%Y-%m-%d')}
• Cantidad promedio: {self.df['cantidad_total'].mean():.1f}
• Cantidad mínima: {self.df['cantidad_total'].min()}
• Cantidad máxima: {self.df['cantidad_total'].max()}

🏪 Pulperías únicas: {self.df['pulperia'].nunique()}
📍 Lugares únicos: {self.df['lugar'].nunique()}
📦 Productos únicos: {self.df['pedido'].nunique()}

🔝 Top 3 Pulperías por Volumen:
"""
        
        top_pulperias = self.df.groupby('pulperia')['cantidad_total'].sum().sort_values(ascending=False).head(3)
        for i, (pulperia, total) in enumerate(top_pulperias.items(), 1):
            summary += f"{i}. {pulperia}: {total:,} unidades\n"
        
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, summary)
    
    def save_model(self):
        """Guardar modelo entrenado"""
        if self.model is None:
            messagebox.showerror("Error", "No hay modelo para guardar")
            return
        
        try:
            model_data = {
                'model': self.model,
                'label_encoders': self.label_encoders,
                'feature_columns': self.feature_columns
            }
            
            with open('modelo_prediccion.pkl', 'wb') as f:
                pickle.dump(model_data, f)
            
            messagebox.showinfo("Éxito", "Modelo guardado como 'modelo_prediccion.pkl'")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar modelo: {str(e)}")
    
    def load_model(self):
        """Cargar modelo guardado"""
        file_path = filedialog.askopenfilename(
            title="Seleccionar modelo",
            filetypes=[("Pickle files", "*.pkl"), ("All files", "*.*")]
        )
        
        if file_path:
            try:
                with open(file_path, 'rb') as f:
                    model_data = pickle.load(f)
                
                self.model = model_data['model']
                self.label_encoders = model_data['label_encoders']
                self.feature_columns = model_data['feature_columns']
                
                messagebox.showinfo("Éxito", "Modelo cargado exitosamente")
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar modelo: {str(e)}")
    
    def load_sample_data(self):
        """Cargar datos de ejemplo si existen"""
        if os.path.exists('datos_ejemplo.csv'):
            try:
                self.df = pd.read_csv('datos_ejemplo.csv')
                self.process_data()
                self.data_status.config(text=f"✅ Datos de ejemplo cargados: {len(self.df)} registros", foreground='green')
            except Exception as e:
                print(f"Error cargando datos de ejemplo: {e}")

def main():
    root = tk.Tk()
    app = PredictorPedidos(root)
    root.mainloop()

if __name__ == "__main__":
    main()