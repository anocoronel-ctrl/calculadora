
from kivymd.app import MDApp
from kivy.uix.screenmanager import Screen, ScreenManager
from kivymd.uix.button import MDRaisedButton
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, Rectangle, Ellipse
from kivy.graphics import RoundedRectangle, Line
from kivy.graphics import PushMatrix, PopMatrix, Translate
from kivy.clock import Clock
from kivy.animation import Animation
from kivy.core.window import Window
from kivy.properties import NumericProperty
import ast
import operator
import math

Window.size = (1050, 650)


class Mascota(Widget):

    movimiento = NumericProperty(0)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.tiempo = 0

        Clock.schedule_interval(self.animar, 1 / 30)

        self.bind(pos=self.dibujar, size=self.dibujar)

        self.dibujar()

    def animar(self, dt):
        self.tiempo += dt
        self.movimiento = math.sin(self.tiempo * 3) * 12
        self.dibujar()

    def dibujar(self, *args):

        self.canvas.clear()

        with self.canvas:

            PushMatrix()
            Translate(0, self.movimiento, 0)

            # Sombra
            Color(0, 0, 0, 0.22)
            Ellipse(
                pos=(self.center_x - 65, self.y + 30),
                size=(130, 20)
            )

            # Cuerpo
            Color(0.12, 0.12, 0.13, 1)
            RoundedRectangle(
                pos=(self.center_x - 70, self.center_y - 100),
                size=(140, 210),
                radius=[25]
            )

            # Pantalla
            Color(0.78, 0.79, 0.81, 1)
            RoundedRectangle(
                pos=(self.center_x - 57, self.center_y - 20),
                size=(114, 105),
                radius=[18]
            )

            # Cara
            Color(1, 1, 1, 1)

            # Ojo izquierdo
            Ellipse(
                pos=(self.center_x - 35, self.center_y + 38),
                size=(19, 25)
            )

            # Ojo derecho
            Ellipse(
                pos=(self.center_x + 15, self.center_y + 38),
                size=(19, 25)
            )

            # Pupilas
            Color(0.12, 0.12, 0.13, 1)

            Ellipse(
                pos=(self.center_x - 29, self.center_y + 45),
                size=(8, 12)
            )

            Ellipse(
                pos=(self.center_x + 21, self.center_y + 45),
                size=(8, 12)
            )

            # Boca
            Color(0.20, 0.20, 0.22, 1)

            Line(
                points=[
                    self.center_x - 17, self.center_y + 30,
                    self.center_x, self.center_y + 20,
                    self.center_x + 17, self.center_y + 30
                ],
                width=3
            )

            # Botones del cuerpo
            Color(0.88, 0.89, 0.91, 1)

            for fila in range(2):
                for columna in range(3):

                    Ellipse(
                        pos=(
                            self.center_x - 42 + columna * 30,
                            self.center_y - 55 - fila * 28
                        ),
                        size=(19, 16)
                    )

            # Piernas
            Color(0.18, 0.18, 0.20, 1)

            Line(
                points=[
                    self.center_x - 30, self.center_y - 100,
                    self.center_x - 35, self.center_y - 125
                ],
                width=5
            )

            Line(
                points=[
                    self.center_x + 30, self.center_y - 100,
                    self.center_x + 35, self.center_y - 125
                ],
                width=5
            )

            # Zapatos
            Color(0.72, 0.73, 0.76, 1)

            Ellipse(
                pos=(self.center_x - 58, self.center_y - 140),
                size=(48, 25)
            )

            Ellipse(
                pos=(self.center_x + 10, self.center_y - 140),
                size=(48, 25)
            )

            PopMatrix()



def calcular_seguro(expresion):

    operaciones = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv
    }

    def evaluar(nodo):

        if isinstance(nodo, ast.Expression):
            return evaluar(nodo.body)

        if isinstance(nodo, ast.Constant):
            if isinstance(nodo.value, (int, float)):
                return nodo.value

        if isinstance(nodo, ast.BinOp):

            tipo = type(nodo.op)

            if tipo not in operaciones:
                raise ValueError("Operación no permitida")

            izquierda = evaluar(nodo.left)
            derecha = evaluar(nodo.right)

            return operaciones[tipo](izquierda, derecha)

        if isinstance(nodo, ast.UnaryOp):

            if isinstance(nodo.op, ast.USub):
                return -evaluar(nodo.operand)

            if isinstance(nodo.op, ast.UAdd):
                return evaluar(nodo.operand)

        raise ValueError("Expresión incorrecta")

    arbol = ast.parse(expresion, mode="eval")

    return evaluar(arbol)





class BotonMinimalista(MDRaisedButton):
    """Botón con relieve, sombra y borde blanco tipo neón."""

    def __init__(self, **kwargs):
        # Conserva el color que se envía desde la calculadora.
        color_fondo = kwargs.get("md_bg_color", (0.19, 0.19, 0.20, 1))
        super().__init__(**kwargs)

        self.md_bg_color = color_fondo
        self._base_color = color_fondo
        self.elevation = 0
        self.radius = [14, 14, 14, 14]
        self._hover = False

        # Sombra suave debajo del botón.
        with self.canvas.before:
            self._sombra_color = Color(1, 1, 1, 0.10)
            self._sombra = RoundedRectangle(
                pos=(self.x + 1, self.y - 3),
                size=self.size,
                radius=[15]
            )

        # Dos líneas superpuestas crean un brillo blanco discreto.
        with self.canvas.after:
            self._brillo_exterior_color = Color(0.88, 0.89, 0.92, 0.18)
            self._brillo_exterior = Line(
                rounded_rectangle=(self.x, self.y, self.width, self.height, 14),
                width=3
            )
            self._borde_color = Color(0.78, 0.79, 0.82, 0.72)
            self._borde = Line(
                rounded_rectangle=(self.x, self.y, self.width, self.height, 14),
                width=1.15
            )

        self.bind(pos=self._actualizar_dibujo, size=self._actualizar_dibujo)
        Window.bind(mouse_pos=self._detectar_mouse)

    def _actualizar_dibujo(self, *args):
        self._sombra.pos = (self.x + 1, self.y - 3)
        self._sombra.size = self.size
        rect = (self.x, self.y, self.width, self.height, 14)
        self._brillo_exterior.rounded_rectangle = rect
        self._borde.rounded_rectangle = rect

    def _detectar_mouse(self, window, pos):
        if not self.get_root_window():
            return

        dentro = self.collide_point(*self.to_widget(*pos))
        if dentro == self._hover:
            return

        self._hover = dentro
        Animation.cancel_all(self, "md_bg_color")

        if dentro:
            Animation(
                md_bg_color=(0.36, 0.36, 0.39, 1),
                duration=0.16
            ).start(self)
            self._sombra_color.rgba = (1, 1, 1, 0.24)
            self._borde_color.rgba = (1, 1, 1, 1)
            self._brillo_exterior_color.rgba = (0.92, 0.93, 0.96, 0.34)
            self._borde.width = 1.8
            self._brillo_exterior.width = 3.5
        else:
            Animation(
                md_bg_color=self._color_original,
                duration=0.20
            ).start(self)
            self._sombra_color.rgba = (1, 1, 1, 0.10)
            self._borde_color.rgba = (0.78, 0.79, 0.82, 0.72)
            self._brillo_exterior_color.rgba = (0.88, 0.89, 0.92, 0.18)
            self._borde.width = 1.15
            self._brillo_exterior.width = 3

    @property
    def _color_original(self):
        return self._base_color

    @_color_original.setter
    def _color_original(self, value):
        self._base_color = value


class Calculadora(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.expresion = ""
        self.historial = []

        # Fondo
        with self.canvas.before:
            Color(0.055, 0.055, 0.06, 1)
            self.fondo = Rectangle(
                pos=self.pos,
                size=self.size
            )

        self.bind(
            pos=self.actualizar_fondo,
            size=self.actualizar_fondo
        )

        principal = BoxLayout(
            orientation="horizontal",
            padding=20,
            spacing=15
        )

        

        panel = BoxLayout(
            orientation="vertical",
            spacing=14,
            padding=17,
            size_hint_x=0.52
        )

        titulo = Label(
            text="[b]CALCULADORA[/b]  by.NICOLAS",
            markup=True,
            font_size=27,
            color=(0.96, 0.96, 0.97, 1),
            size_hint_y=0.12
        )

        panel.add_widget(titulo)

        # Pantalla
        self.pantalla = TextInput(
            text="0",
            readonly=True,
            multiline=False,
            halign="right",
            font_size=36,
            foreground_color=(0.98, 0.98, 0.99, 1),
            background_color=(0.13, 0.13, 0.14, 1),
            size_hint_y=0.18
        )

        panel.add_widget(self.pantalla)

        # Teclado
        teclado = GridLayout(
            cols=4,
            rows=5,
            spacing=12,
            padding=8,
            size_hint_y=0.70,
            row_force_default=True,
            row_default_height=66
        )

        botones = [
            ("7", "numero"),
            ("8", "numero"),
            ("9", "numero"),
            ("÷", "operador"),

            ("4", "numero"),
            ("5", "numero"),
            ("6", "numero"),
            ("×", "operador"),

            ("1", "numero"),
            ("2", "numero"),
            ("3", "numero"),
            ("-", "operador"),

            ("0", "numero"),
            (".", "numero"),
            ("C", "limpiar"),
            ("+", "operador"),

            ("⌫", "limpiar"),
            ("(", "operador"),
            (")", "operador"),
            ("=", "igual")
        ]

        for texto, tipo in botones:

            colores = {
                "numero": (0.19, 0.19, 0.20, 1),
                "operador": (0.30, 0.30, 0.32, 1),
                "limpiar": (0.42, 0.42, 0.44, 1),
                "igual": (0.88, 0.88, 0.90, 1)
            }

            boton = BotonMinimalista(
                text=texto,
                font_size=26,
                md_bg_color=colores[tipo],
                text_color=(0.08, 0.08, 0.09, 1) if tipo == "igual"
                           else (0.97, 0.97, 0.98, 1),
                size_hint=(1, 1)
            )

            boton.bind(
                on_release=lambda instancia, valor=texto:
                self.presionar(valor)
            )

            teclado.add_widget(boton)

        panel.add_widget(teclado)

        principal.add_widget(panel)

        

        derecha = BoxLayout(
            orientation="vertical",
            spacing=10,
            size_hint_x=0.48
        )

        subtitulo = Label(
            text="[b]MI CALCULADORA ANIMADA[/b]",
            markup=True,
            font_size=21,
            color=(0.92, 0.92, 0.94, 1),
            size_hint_y=0.12
        )

        derecha.add_widget(subtitulo)

        # Personaje animado
        self.mascota = Mascota(
            size_hint=(1, 0.65)
        )

        derecha.add_widget(self.mascota)

        # Historial
        # Encabezado del historial con botón para borrarlo.
        encabezado_historial = BoxLayout(
            orientation="horizontal",
            spacing=10,
            size_hint_y=0.12
        )

        historial_titulo = Label(
            text="[b]HISTORIAL DE OPERACIONES[/b]",
            markup=True,
            font_size=19,
            color=(0.82, 0.83, 0.85, 1),
            halign="left",
            valign="middle"
        )

        boton_borrar_historial = BotonMinimalista(
            text="BORRAR",
            font_size=13,
            size_hint=(None, 1),
            width=105,
            md_bg_color=(0.30, 0.30, 0.32, 1),
            text_color=(0.97, 0.97, 0.98, 1)
        )
        boton_borrar_historial.bind(
            on_release=lambda instancia: self.borrar_historial()
        )

        encabezado_historial.add_widget(historial_titulo)
        encabezado_historial.add_widget(boton_borrar_historial)
        derecha.add_widget(encabezado_historial)

        self.lista_historial = Label(
            text="Todavía no hay operaciones",
            markup=True,
            font_size=23,
            color=(0.94, 0.94, 0.95, 1),
            halign="left",
            valign="top",
            size_hint_y=None
        )

        self.lista_historial.bind(
            texture_size=self.ajustar_historial
        )

        scroll = ScrollView(
            size_hint=(1, 0.30)
        )

        scroll.add_widget(self.lista_historial)

        derecha.add_widget(scroll)

        principal.add_widget(derecha)

        self.add_widget(principal)

    # =================================
    # ACTUALIZAR FONDO
    # =================================

    def actualizar_fondo(self, *args):

        self.fondo.pos = self.pos
        self.fondo.size = self.size

    # =================================
    # AJUSTAR HISTORIAL
    # =================================

    def ajustar_historial(self, instancia, tamaño):

        instancia.height = tamaño[1]
        instancia.text_size = (instancia.width, None)

    def borrar_historial(self):
        """Elimina todos los registros del historial de operaciones."""
        self.historial.clear()
        self.lista_historial.text = "Todavía no hay operaciones"

    # =================================
    # BOTONES
    # =================================




    def presionar(self, valor):

        if valor == "C":

            self.expresion = ""
            self.pantalla.text = "0"
            return

        if valor == "⌫":

            self.expresion = self.expresion[:-1]

            self.pantalla.text = self.expresion or "0"
            return

        if valor == "=":

            self.resolver()
            return

        equivalencias = {
            "×": "*",
            "÷": "/"
        }

        valor = equivalencias.get(valor, valor)

        self.expresion += valor

        self.pantalla.text = self.expresion

    # =================================
    # REALIZAR OPERACION
    # =================================

    def resolver(self):

        if not self.expresion:
            return

        try:

            resultado = calcular_seguro(self.expresion)

            if not math.isfinite(resultado):
                raise ValueError("Resultado no válido")

            if isinstance(resultado, float):
                if resultado.is_integer():
                    resultado = int(resultado)
                else:
                    resultado = round(resultado, 8)

            operacion = self.expresion
            registro = f"{operacion} = {resultado}"

            self.historial.insert(0, registro)

            self.lista_historial.text = (
                "[b]" + "\n".join(self.historial) + "[/b]"
            )

            self.expresion = str(resultado)

            self.pantalla.text = str(resultado)

        except ZeroDivisionError:

            self.pantalla.text = "Error: división por 0"
            self.expresion = ""

        except Exception:

            self.pantalla.text = "Operación incorrecta"
            self.expresion = ""


# =====================================
# APLICACION
# =====================================

class MiCalculadoraApp(MDApp):

    def build(self):

        self.title = "Calculadora Animada"

        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Gray"

        administrador = ScreenManager()

        pantalla = Calculadora(name="principal")

        administrador.add_widget(pantalla)

        return administrador


if __name__ == "__main__":

    MiCalculadoraApp().run()
